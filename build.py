"""content.py から、ページ・ファクトシート・縮小版・一括ダウンロードの zip を作る。

    python build.py                       # 文面を直したとき。index.html / fact_sheet_*.txt / 縮小版 / zip を作り直す
    python build.py --import <ゲーム本体>   # 素材を持ち込んでから、上と同じことをする

--import はゲーム本体のチェックアウト（marketing/素材 と release/banner/steam がある所）から、
スクリーンショット・ループ動画・ロゴとカプセル・トレーラーを、ここの名前へ付け替えて写す。
トレーラーと zip は Git に入れない（README「配布アセットの置き場」）。作り直したら Releases へ上書きする。
"""

import html
import os
import shutil
import sys
import textwrap
import unicodedata
import zipfile

from PIL import Image

import build_thumbs
import content as c

ROOT = os.path.dirname(os.path.abspath(__file__))
IMAGES = "assets/images"
LOOPS_DIR = "assets/gifs"
BRANDING_DIR = "assets/branding"
VIDEO_DIR = "assets/video"
POSTER = "assets/video/trailer_poster.webp"
ZIP = "downloads/DesktopForge_PressKit.zip"
# ゲーム本体側の置き場。トレーラーは版を上げたらここを変える。
SRC_SHOTS = "marketing/素材/画像/screenshot"
SRC_LOOPS = "marketing/素材/動画/説明文"
SRC_BRANDING = "release/banner/steam"
SRC_TRAILER = "marketing/素材/動画/Trailer/DesktopForge_Trailer_05_{steam}.mp4"
SRC_THUMBNAIL = "marketing/素材/画像/trailer_thumbnail/trailer_thumbnail.png"


def shot_file(name, lang):
    return "%s/%s_%s.png" % (IMAGES, name, lang)


def loop_file(name, lang):
    return "%s/%s%s.mp4" % (LOOPS_DIR, name, c.SUFFIX_LOOP[lang])


def branding_file(name, lang):
    # 日本語版があるものだけ _ja を付ける。中国語は英語版を使う。
    has_ja = next(b[2] for b in c.BRANDING if b[0] == name)
    return "%s/%s%s.png" % (BRANDING_DIR, name, "_ja" if lang == "ja" and has_ja else "")


# ---------------------------------------------------------------- 持ち込み

def import_assets(game):
    def copy(src, dst):
        src = os.path.join(game, src)
        if not os.path.exists(src):
            sys.exit("not found: " + src)
        shutil.copyfile(src, dst)
        print("copied", dst)

    for local, name, *_ in c.SHOTS:
        for lang in c.LANGS:
            copy("%s/%s_%s.png" % (SRC_SHOTS, local, c.STEAM_LANG[lang]), shot_file(name, lang))
    for local, name, *_ in c.LOOPS:
        for lang in c.LANGS:
            copy("%s/%s_%s.mp4" % (SRC_LOOPS, local, c.STEAM_LANG[lang]), loop_file(name, lang))
    for name, src, has_ja, *_ in c.BRANDING:
        copy("%s/%s.png" % (SRC_BRANDING, src), branding_file(name, "en"))
        if has_ja:
            copy("%s/japanese/%s_japanese.png" % (SRC_BRANDING, src), branding_file(name, "ja"))
    for lang in c.LANGS:
        copy(SRC_TRAILER.format(steam=c.STEAM_LANG[lang]), "%s/%s" % (VIDEO_DIR, c.TRAILER_FILE[lang]))
    Image.open(os.path.join(game, SRC_THUMBNAIL)).convert("RGB").resize((960, 540), Image.LANCZOS).save(
        POSTER, "WEBP", quality=86, method=6)
    print("wrote", POSTER)


# ---------------------------------------------------------------- ファクトシート

def width(s):
    return sum(2 if unicodedata.east_asian_width(ch) in "WF" else 1 for ch in s)


def fact_rows(lang):
    sheet = c.SHEET[lang]
    return c.FACTS[lang] + [("Steam", c.STEAM), (sheet["presskit"], c.PRESSKIT), (sheet["trailer"], sheet["trailer_value"])]


def write_fact_sheet(lang):
    sheet = c.SHEET[lang]
    rule = "=" * 64

    def para(text):
        # 英語だけ折り返す。日本語・中国語は折り返すと語の途中で切れるので、エディターに任せる。
        return textwrap.fill(text, 92) if lang == "en" else text

    def section(title, body):
        return "\n%s\n%s\n%s\n\n%s\n" % (rule, title, rule, body)

    rows = fact_rows(lang)
    pad = max(width(k) for k, _ in rows) + 2
    facts = "\n".join(k + ":" + " " * (pad - width(k)) + v for k, v in rows)
    bullet = "・" if lang != "en" else "- "
    out = sheet["title"] + "\n" + c.STEAM + "\n"
    out += section(sheet["sections"][0], facts)
    out += section(sheet["sections"][1], "\n\n".join(para(p) for p in c.ABOUT[lang]))
    out += section(sheet["sections"][2], "\n".join(bullet + f for f in c.FEATURES[lang]))
    out += section(sheet["sections"][3], "\n\n".join(para(p) for p in c.DEVELOPER[lang]))
    out += section(sheet["sections"][4], para(c.USAGE[lang]))
    out += section(sheet["sections"][5], "\n".join("%s: %s" % kv for kv in c.CONTACT[lang]))
    with open("fact_sheet_%s.txt" % lang, "w", encoding="utf-8", newline="\n") as f:
        f.write(out)
    print("wrote fact_sheet_%s.txt" % lang)


# ---------------------------------------------------------------- zip

def zip_members():
    members = ["fact_sheet_%s.txt" % lang for lang in c.LANGS]
    members += [shot_file(s[1], lang) for s in c.SHOTS for lang in c.LANGS]
    members += [loop_file(l[1], lang) for l in c.LOOPS for lang in c.LANGS]
    members += sorted({branding_file(b[0], lang) for b in c.BRANDING for lang in c.LANGS})
    return members


def write_zip():
    folder = {IMAGES: "screenshots", LOOPS_DIR: "loops", BRANDING_DIR: "branding"}
    os.makedirs(os.path.dirname(ZIP), exist_ok=True)
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as z:
        for path in zip_members():
            sub = folder.get(os.path.dirname(path))
            z.write(path, "DesktopForge_PressKit/" + (sub + "/" if sub else "") + os.path.basename(path))
    print("wrote %s (%s)" % (ZIP, mb(ZIP)))


def mb(path):
    return "%dMB" % round(os.path.getsize(path) / 1_000_000)


# ---------------------------------------------------------------- ページ

def esc(s):
    return html.escape(s, quote=True)


def each(make, tag="span", cls="", raw=False):
    """言語ごとの要素を l-ja / l-en / l-zh の組で並べる。make(lang) が中身を返す。raw なら HTML のまま入れる。"""
    return "".join('<%s class="%sl-%s">%s</%s>' % (tag, cls + " " if cls else "", lang, make(lang) if raw else esc(make(lang)), tag)
                   for lang in c.LANGS)


def ui(key, tag="span", cls="", raw=False):
    return each(lambda lang: c.UI[key][lang], tag, cls, raw)


def facts_table(rows, cls="facts"):
    return '<table class="%s">\n' % cls + "\n".join(
        "  <tr><th>%s</th><td>%s</td></tr>" % (esc(k), v) for k, v in rows) + "\n</table>"


def link(url, text=None):
    return '<a href="%s">%s</a>' % (esc(url), esc(text or url.split("://", 1)[1]))


def header():
    out = ['<header>\n  <div class="wrap">']
    out.append("    " + "".join('<img class="logo l-%s" src="%s" alt="Desktop Forge">' % (lang, branding_file("logo_1280x720", lang)) for lang in c.LANGS))
    out.append('    <h1 class="visually-hidden">Desktop Forge</h1>')
    out.append("    " + each(lambda lang: c.TAGLINE[lang], "p", "tagline"))
    out.append('    <div class="switch">' + "".join(
        '<button type="button" id="btn-%s" aria-pressed="false">%s</button>' % (lang, c.UI["lang_name"][lang]) for lang in c.LANGS) + "</div>")
    out.append('    <nav class="anchors">' + each(lambda lang: "".join(
        '<a href="#%s">%s</a>' % (a, c.UI["nav_" + a][lang]) for a in ["trailer", "about", "media", "downloads", "contact"]), raw=True) + "</nav>")
    out.append("  </div>\n</header>")
    return out


def trailer():
    # YouTube の ID が決まるまでは、Releases の mp4 をそのまま再生する。preload="none" で、
    # 再生を押すまで 50MB を読み込まない。display はクラス側（.trailer-player）に置くこと。
    out = ['<section id="trailer">\n  <div class="wrap">', "    " + ui("nav_trailer", "h2"), '    <div style="margin-top:18px;">']
    for lang in c.LANGS:
        out.append('      <video class="l-%s trailer-player" controls preload="none" playsinline poster="%s" src="%s%s"></video>'
                   % (lang, POSTER, c.RELEASE, c.TRAILER_FILE[lang]))
    out.append("    </div>")
    out.append('    <p class="lead" style="margin-top:12px;">' + ui("trailer_lead") + "</p>")
    out.append('    <div class="buttons">')
    out.append('      <a class="btn" href="%s">%s</a>' % (c.STEAM, ui("steam_button")))
    for lang in c.LANGS:
        size = mb("%s/%s" % (VIDEO_DIR, c.TRAILER_FILE[lang]))
        out.append('      <a class="btn ghost" href="%s%s" download>%s</a>' % (
            c.RELEASE, c.TRAILER_FILE[lang], each(lambda ui_lang: "%s — %s（%s）" % (c.UI["trailer_download"][ui_lang], c.UI["lang_name"][lang], size))))
    out.append("    </div>\n  </div>\n</section>")
    return out


def about():
    out = ['<section id="about">\n  <div class="wrap">']
    for lang in c.LANGS:
        u = c.UI
        out.append('    <div class="l-%s">' % lang)
        out.append("      <h2>%s</h2>" % u["about"][lang])
        out += ["      <p>%s</p>" % esc(p) for p in c.ABOUT[lang]]
        out.append("      <h3>%s</h3>\n      <ul>" % u["features"][lang])
        out += ["        <li>%s</li>" % esc(f) for f in c.FEATURES[lang]]
        out.append("      </ul>")
        out.append("      <h3>%s</h3>" % u["facts"][lang])
        out.append(facts_table([(k, esc(v)) for k, v in c.FACTS[lang]] + [("Steam", link(c.STEAM))]))
        out.append("      <h3>%s</h3>" % u["developer"][lang])
        out += ["      <p>%s</p>" % esc(p) for p in c.DEVELOPER[lang]]
        out.append("    </div>")
    out.append("  </div>\n</section>")
    return out


def media():
    out = ['<section id="media">\n  <div class="wrap">', "    " + ui("shots", "h2"), "    " + ui("shots_lead", "p", "lead", raw=True)]
    out.append('    <div class="grid" id="shots">')
    for _, name, *captions in c.SHOTS:
        cap = dict(zip(c.LANGS, captions))
        out.append("      <figure>")
        for lang in c.LANGS:
            out.append('        <a class="l-%s" href="%s"><img src="assets/thumbs/%s_%s.webp" alt="%s" loading="lazy"></a>'
                       % (lang, shot_file(name, lang), name, lang, esc(cap[lang])))
        out.append("        <figcaption>%s</figcaption>\n      </figure>" % each(lambda lang: cap[lang]))
    out.append("    </div>")

    out.append('\n    <h2 style="margin-top:44px;">' + ui("loops") + "</h2>")
    out.append("    " + ui("loops_lead", "p", "lead"))
    out.append('    <div class="grid" id="gifs">')
    for _, name, ja, en, zh, wide in c.LOOPS:
        cap = {"ja": ja, "en": en, "zh": zh}
        out.append("      <figure%s>" % (' class="wide"' if wide else ""))
        for lang in c.LANGS:
            out.append('        <video class="l-%s" src="%s" autoplay loop muted playsinline preload="metadata"></video>' % (lang, loop_file(name, lang)))
        out.append("        <figcaption>%s</figcaption>\n      </figure>" % each(
            lambda lang: '%s — <a href="%s">%s</a>' % (esc(cap[lang]), loop_file(name, lang), c.UI["download"][lang]), raw=True))
    out.append("    </div>")

    out.append('\n    <h2 style="margin-top:44px;">' + ui("branding", raw=True) + "</h2>")
    out.append("    " + ui("branding_lead", "p", "lead"))
    out.append('    <div class="grid" id="branding">')
    for name, _, has_ja, *captions in c.BRANDING:
        cap = dict(zip(c.LANGS, captions))
        out.append("      <figure>")
        for lang in (c.LANGS if has_ja else ["en"]):
            f = branding_file(name, lang)
            cls = ' class="l-%s"' % lang if has_ja else ""
            out.append('        <a%s href="%s"><img src="%s" alt="%s" loading="lazy"></a>' % (cls, f, f, esc(cap[lang])))
        out.append("        <figcaption>%s</figcaption>\n      </figure>" % each(lambda lang: cap[lang]))
    out.append("    </div>\n  </div>\n</section>")
    return out


def downloads():
    counts = {"shots": len(c.SHOTS) * len(c.LANGS), "scenes": len(c.SHOTS), "loops": len(c.LOOPS) * len(c.LANGS),
              "loop_scenes": len(c.LOOPS), "branding": len({branding_file(b[0], l) for b in c.BRANDING for l in c.LANGS})}
    out = ['<section id="downloads">\n  <div class="wrap">', "    " + ui("downloads", "h2"), '    <div class="buttons">']
    out.append('      <a class="btn" href="%sDesktopForge_PressKit.zip" download>%s</a>'
               % (c.RELEASE, each(lambda lang: "%s（%s）" % (c.UI["zip_button"][lang], mb(ZIP)))))
    for lang in c.LANGS:
        out.append('      <a class="btn ghost" href="fact_sheet_%s.txt">fact_sheet_%s.txt</a>' % (lang, lang))
    out.append("    </div>")
    out.append('    <p class="lead" style="margin-top:14px;">' + each(lambda lang: c.ZIP_LEAD[lang].format(**counts)) + "</p>")
    for lang in c.LANGS:
        out.append('    <div class="l-%s">\n      <h3>%s</h3>\n      <p>%s</p>\n    </div>' % (lang, c.UI["usage"][lang], esc(c.USAGE[lang])))
    out.append("  </div>\n</section>")
    return out


def contact():
    out = ['<section id="contact">\n  <div class="wrap">', "    " + ui("contact", "h2")]
    for lang in c.LANGS:
        rows = [(k, link("mailto:" + v, v) if "@" in v else esc(v)) for k, v in c.CONTACT[lang]] + [("Steam", link(c.STEAM))]
        out.append(facts_table(rows, "facts l-" + lang))
    out.append("    " + ui("contact_note", "div", "note"))
    out.append("  </div>\n</section>")
    return out


def write_page():
    body = []
    for part in [header(), trailer(), about(), media(), downloads(), contact()]:
        body.append("\n".join(part))
    body.append('<footer>\n  <div class="wrap">Desktop Forge — Press Kit &nbsp;/&nbsp; © Kotatsu Games</div>\n</footer>')
    with open("template.html", encoding="utf-8") as f:
        template = f.read()
    with open("index.html", "w", encoding="utf-8", newline="\n") as f:
        f.write(template.replace("{{BODY}}", "\n\n".join(body)))
    print("wrote index.html")


def main():
    os.chdir(ROOT)
    if "--import" in sys.argv:
        import_assets(sys.argv[sys.argv.index("--import") + 1])
    for lang in c.LANGS:
        write_fact_sheet(lang)
    build_thumbs.main()
    write_zip()
    write_page()


if __name__ == "__main__":
    main()
