# Desktop Forge — Press Kit

『Desktop Forge』のプレスキット。GitHub Pages で公開している。

**公開 URL: https://xz585a.github.io/desktop-forge-presskit/**

この URL は3回のプレスリリースすべてで使い回す。**変えない。**
`?lang=ja` / `?lang=en` / `?lang=zh` を付けると、その言語で開く（中国語圏のメディアへ送るときに使う）。

## 作り方

**`index.html` と `fact_sheet_*.txt` は手で直さない。** 文面と収録物の一覧は `content.py` にまとめてあり、
`build.py` がページ・ファクトシート・縮小版・zip を作る。

```bash
python build.py                                        # 文面を直したとき
python build.py --import C:/Users/xz/Godot/033-desktop-smith   # 素材を撮り直したとき
```

| ファイル | 役割 |
| --- | --- |
| `content.py` | 文面（日英中）、スクリーンショット・ループ・ロゴの一覧と見出し。**直すのはここ** |
| `template.html` | ページの外枠（CSS と言語切り替えの JS）。本文は `build.py` が埋める |
| `build.py` | 上の2つから `index.html`・`fact_sheet_{ja,en,zh}.txt`・zip を作る。`--import` でゲーム本体から素材を写す |
| `build_thumbs.py` | `assets/images` の縮小版を `assets/thumbs` に作る（`build.py` が呼ぶ） |

概要と特徴は、ゲーム本体側の `marketing/施策/ストア説明文.md` と同じ主張に揃える。
食い違うと、記者がどちらを引いてもページと違う説明になる。

`--import` が読む場所（ゲーム本体のチェックアウトから見て）:

| 素材 | 置き場 |
| --- | --- |
| スクリーンショット | `marketing/素材/画像/screenshot/<番号>_<名前>_<english\|japanese\|schinese>.png` |
| ループ動画 | `marketing/素材/動画/説明文/<名前>_<言語>.mp4`（ストア説明文の動画と同じもの） |
| ロゴ・カプセル | `release/banner/steam/desktop_forge_*_v31.png`（日本語版は `japanese/`） |
| トレーラー | `marketing/素材/動画/Trailer/DesktopForge_Trailer_05_<言語>.mp4` |
| トレーラーの静止画 | `marketing/素材/画像/trailer_thumbnail/trailer_thumbnail.png` |

版を上げたら `build.py` の `SRC_*` を直す。

## 言語切り替え

ページ上部のボタンで日本語・英語・中国語を切り替える。**本文だけでなく、素材のキャプションや
ボタンのラベル、スクリーンショットとループ動画の UI の言語も含めて全体が切り替わる。**

- 初期表示は `?lang=`、前回の選択（`localStorage`）、ブラウザの言語設定の順で決まる。どれでもなければ英語
- JS が無効な場合は3言語とも表示される（情報が消えないことを優先）
- マークアップは `class="l-ja"` / `class="l-en"` / `class="l-zh"` の組で置く（`build.py` の `each()` が作る）

**`<video>` や `<iframe>` にインライン `style` で `display` を書かないこと。**言語切り替えの
`display:none` に勝ち、3言語が同時に出る。トレーラーの高さは `.trailer-player` の
`aspect-ratio: 16 / 9` が担っている。

## 中身

```text
.
├── index.html          プレスキット本体（3言語を1ページに併記）※build.py が作る
├── fact_sheet_ja.txt   日本語のファクトシート ※build.py が作る
├── fact_sheet_en.txt   英語
├── fact_sheet_zh.txt   簡体字中国語
├── assets/
│   ├── images/         スクリーンショットの原寸（PNG）
│   ├── thumbs/         一覧表示用の縮小版（WebP）※build_thumbs.py が作る
│   ├── branding/       ロゴ・カプセル画像（Steam へ出したものと同じ原寸）
│   ├── gifs/           ループ動画（mp4）
│   └── video/          トレーラーの静止画（trailer_poster.webp）と mp4 ※mp4 は Git 管理外
└── downloads/          一括ダウンロード用の zip  ※Git 管理外
```

### ファイル名

**ここのファイル名は公開URLとして固定しているので変えない。**記事から直接リンクされている。

- スクリーンショット: `<番号>_<名前>_<ja|en|zh>.png`（例: `03_appraisal_zh.png`）
- ループ動画: 英語は言語なし、ほかは `_ja` / `_zh`（例: `loop_traits.mp4` / `loop_traits_ja.mp4`）。旧版からの URL を保つため
- ロゴ・カプセル: 英語は言語なし、日本語版があるものだけ `_ja`。中国語は英語版を使う
- 手元（ゲーム本体）の素材は Steam の言語コード `_english` / `_japanese` / `_schinese`。`--import` が付け替える

番号は、旧版から続く公開 URL を保ったまま場面を足したので、ページでの並び順とは一致しない。
並び順はストアのスクリーンショットと同じで、`content.py` の `SHOTS` の順。

## 現在の収録物（2026-12-03 刷新）

発売（2026-12-07、基本プレイ無料）の大型アップデートの内容で、ストアページと同じ素材に揃えた。

- スクリーンショット **12場面 × 日英中 = 36枚**（1920×1080、無加工の PNG）。ストアのスクリーンショットと同じもの
- ループ動画 **5場面 × 日英中 = 15本**。ストア説明文の動画と同じもの（工房、職人2人、鑑定2本、品評会、世界図）
- トレーラー **日英中3本**（各約100秒。字幕もゲーム内の表示もそれぞれの言語）
- ロゴ（透過 PNG）とカプセル画像6点（v31）。ロゴとメインカプセルは日本語版も
- ファクトシート 日英中
- 一括ダウンロード用 zip（約57MB。ページに載っているものだけを入れる。トレーラーは容量の都合で含めない）

**旧 UI だけの場面（06 図鑑・07 工房拡張・08 採用・09 世界図・10 受注・11 国の詳細）と、
旧ループ（overview・interact・adventure_depart・adventure_log）はページと zip から外したが、ファイルは消していない。**
過去の記事から直接リンクされているため。`content.py` に載っていないファイルは、ページにも zip にも出ない。

## トレーラー

**YouTube の ID が決まるまでは、Releases の mp4 をページで直接再生している。**`<video preload="none">` なので、
再生を押すまで読み込まない。ID が決まったら、`build.py` の `trailer()` を `youtube-nocookie.com/embed/<id>` の
iframe に戻し、`content.py` の `SHEET` のトレーラーの行を YouTube の URL にする。mp4 のダウンロードボタンは残す（編集部が使う）。

**旧トレーラーの YouTube（v03 `lH1CPiquSWI` / `MmC9m-qBp0Q`、2026-12-03 まで埋め込んでいた `k6giLq7QAT8` / `clRU4E9Q09Y`）は削除しない。**
ファミ通.com と gamebiz の記事から導線が通っており、非公開にすると記事側の埋め込みが死ぬ。

## 配布アセットの置き場

**zip とトレーラーの mp4 は、リポジトリに入れない。** GitHub Releases の `assets`
タグへ置き、ページからはそこへリンクする。

```text
https://github.com/xz585a/desktop-forge-presskit/releases/download/assets/DesktopForge_PressKit.zip
https://github.com/xz585a/desktop-forge-presskit/releases/download/assets/DesktopForge_Trailer.mp4      英語
https://github.com/xz585a/desktop-forge-presskit/releases/download/assets/DesktopForge_Trailer_ja.mp4   日本語
https://github.com/xz585a/desktop-forge-presskit/releases/download/assets/DesktopForge_Trailer_zh.mp4   中国語
```

理由は、**これらだけが繰り返し差し替わるうえに大きい**こと。Git はバイナリの差分を
持てないので、作り直すたびに丸ごと履歴へ積み上がり、あとから減らせない。
実際、zip は4回作り直した時点で履歴に129MB、トレーラーは1回の差し替えで137MB を占めていた。

更新は**同じファイル名で上書き**する。URL が変わらない。

```bash
gh release upload assets downloads/DesktopForge_PressKit.zip --clobber
gh release upload assets assets/video/DesktopForge_Trailer.mp4 assets/video/DesktopForge_Trailer_ja.mp4 assets/video/DesktopForge_Trailer_zh.mp4 --clobber
```

Releases の mp4 は `application/octet-stream` で配られるが、`<video>` ではそのまま再生できる（2026-12-03 に確認）。

スクリーンショットの PNG とループ動画は、これまでどおり Git で管理する。
配布物そのもので、差し替えの頻度も低いため。**ただしコミットするのは公開する確定版だけ**にする
（撮り直しの途中経過を入れると、上と同じことが起きる）。

### 画像形式と、原寸／縮小版の分担

配布する原寸は **PNG。**ドット絵は輪郭がはっきりしているため、JPEG の圧縮では色の
にじみが出る。編集部は記事用に一部を切り出して拡大するので、そこで粗が見える。

原寸を一覧に並べるとページが数十MBになり、回線の細い環境では開かれずに閉じられる。
そこで**表示と配布を分けている。**

| 置き場 | 形式 | 役割 |
| --- | --- | --- |
| `assets/images/` | PNG（原寸 1920×1080） | クリック時のリンク先。zip の中身。**これが配布物** |
| `assets/thumbs/` | WebP（幅960px） | 一覧表示のみ。1枚 20〜100KB |

原寸が消えた分の縮小版は自動で削除される。`assets/thumbs/` を直接編集しない。

## 公開の手順

1. `python build.py`（素材を撮り直したなら `--import`）
2. ローカルで確かめる: `python -m http.server 8765` で開き、3言語を切り替えて見る
3. zip とトレーラーを Releases へ上書きアップロードする（上記）
4. コミットして push する。GitHub Pages への反映は数十秒〜数分

## 制約

- **1ファイル 100MB まで**（Releases 側は 2GB まで）。ページに直接置く mp4 は
  20〜30MB に収め、トレーラーは Releases か YouTube へ逃がす
- サイト全体で 1GB まで
- **このリポジトリはパブリック。** 未公開の情報を含むファイルを置かない
