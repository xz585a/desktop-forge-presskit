"""プレスキットの文面と収録物の一覧（日英中）。index.html と fact_sheet_*.txt はここから build.py で作る。

文面を直すときはここだけを直し、`python build.py` を実行する。index.html と fact_sheet を手で直さない。
概要・特徴はゲーム本体側の marketing/施策/ストア説明文.md と同じ主張に揃える。
"""
LANGS = ["ja", "en", "zh"]
STEAM = "https://store.steampowered.com/app/5016990/"
PRESSKIT = "https://xz585a.github.io/desktop-forge-presskit/"
EMAIL = "xz585a@gmail.com"

TAGLINE = {
    "ja": "デスクトップの片隅に置く、小さな鍛冶工房。個性のある職人たちが勝手に素材を集め、剣を打つ。その一振りを冒険者へ託せば、剣の出来が彼らの生死を分ける。最強の剣を目指し、品評会で国一番を狙え。",
    "en": "A tiny forge in the corner of your desktop. Quirky artisans gather materials and hammer out blades on their own. Hand one to an adventurer, and your blade decides whether they make it back. Chase the ultimate sword, and win the exhibitions to become the finest smith in the land.",
    "zh": "一间常驻在桌面角落的小小锻造工坊。个性鲜明的工匠们会自行收集素材、铸造宝剑。把剑托付给冒险者——你铸的这一把，决定他们能否生还。以最强之剑为目标，在品评会上争夺全国第一！",
}

FACTS = {
    "ja": [
        ("タイトル", "Desktop Forge"),
        ("ジャンル", "放置・制作経営シミュレーション / デスクトップコンパニオン"),
        ("プラットフォーム", "PC（Windows / Steam）"),
        ("対応言語", "日本語、英語、簡体字中国語（テキスト・音声なし）"),
        ("発売日", "2026年12月7日"),
        ("価格", "基本プレイ無料（DLC あり）"),
        ("開発", "Kotatsu Games（個人開発）"),
    ],
    "en": [
        ("Title", "Desktop Forge"),
        ("Genre", "Idle crafting & management sim / desktop companion"),
        ("Platform", "PC (Windows / Steam)"),
        ("Languages", "English, Japanese, Simplified Chinese (text; no voice acting)"),
        ("Release", "December 7, 2026"),
        ("Price", "Free to play (optional DLC)"),
        ("Developer", "Kotatsu Games (solo)"),
    ],
    "zh": [
        ("标题", "Desktop Forge"),
        ("类型", "放置制作经营模拟 / 桌面伴侣"),
        ("平台", "PC（Windows / Steam）"),
        ("支持语言", "简体中文、英语、日语（文本，无语音）"),
        ("发售日期", "2026年12月7日"),
        ("价格", "基本免费游玩（另有 DLC）"),
        ("开发", "Kotatsu Games（个人开发）"),
    ],
}

ABOUT = {
    "ja": [
        "『Desktop Forge』は、作業中のデスクトップの片隅に置いたまま進行する、放置型の制作・経営シミュレーションです。自律的に動く職人たちを見守りながら剣を打ち、その剣を冒険者へ託して、ダンジョンの奥へ送り出します。2026年12月7日に Steam で発売、基本プレイ無料です。",
        "職人には、能力だけでなく200種類以上の個性と、得意分野、好き嫌いがあります。プレイヤーは一人ずつ指示を出すのではなく、任せる仕事を決めます。職人たちは自分で採集・加工・鍛造・休憩を選んで動き、誰をどの工程に置くかが、工房の流れと完成する剣を変えていきます。個性は働くほど育ち、育て上げた職人はその個性を弟子へ継承できます。",
        "投入した素材、担当した職人、そのときの気分と腕によって、剣は一本ごとに切れ味・耐久力・エンチャントの配分と品質が変わります。打ち上がったばかりの剣は真価が分からず、鑑定を進めることで段階的に明らかになります。",
        "工房の外には、8つの町と、町ごとに1つずつ、8つのダンジョンがあります。魔物の荒れはプレイヤーが見ていない間も毎日満ち引きし、荒れたまま放っておかれた巣からは、強い魔物が這い出して隣の町を襲います。その世界に手を伸ばせるのは、あなたが打った剣だけです。",
        "剣は、工房を訪れた冒険者へ託します。冒険者は工房の従業員ではありません。指揮することも、呼び戻すこともできず、関われるのは彼らが持つ剣だけです。求めに応えた剣は冒険者を最後まで運び、報酬と名声、そして次の剣の材料になる魔物の素材を持ち帰ります。力の足りない剣を持たせた冒険者は、二度と工房へ戻りません。",
        "良い素材を産する3つの村とは、依頼に応えるほど縁が深まり、町では手に入らない希少な素材が届くようになります。品評会では、打った剣を親方たちの剣と並べ、9人の審査員のもとで順位と特別賞を競います。",
    ],
    "en": [
        "Desktop Forge is an idle crafting and management sim that runs in a small window at the edge of your desktop while you work. You watch autonomous artisans forge swords, then hand those swords to adventurers and send them into the depths of the dungeons. It launches on Steam on December 7, 2026, free to play.",
        "Every artisan has more than a set of stats: over 200 traits, plus their own specialties, likes and dislikes. You never direct them move by move — you decide which jobs each of them may take, and they choose when to gather, process, forge or rest. Who you put on which stage shapes the flow of the workshop and the swords that come out of it. Traits grow the more they work, and a seasoned artisan can pass a trait on to an apprentice.",
        "The materials used, the artisans involved, their mood and their skill shape how each sword splits between edge, durability and enchantment, and how fine it turns out. A newly forged blade hides its true nature; appraisal uncovers it step by step.",
        "Beyond your walls lie eight towns, each with a dungeon of its own. The monsters rise and settle every day, whether or not you are watching, and a den left to rage for too long lets something strong crawl out to attack the town beside it. The only thing that reaches into that world is the sword you forged.",
        "Your swords go to the adventurers who visit the workshop. They are not your employees — you cannot command them or call them back. The only thing you have any say in is the blade in their hands. A sword that answers what the dungeon demands carries its bearer through to the end, and they come back with coin, renown, and monster materials for your next sword. Send someone out with a blade that isn't good enough, and they never return.",
        "Three villages produce the finest materials. The more of their requests you answer, the deeper your bond grows, and their caravans start bringing rare materials no town will sell you. At exhibitions, your blades stand beside those of master smiths before nine judges, competing for rank and special prizes.",
    ],
    "zh": [
        "《Desktop Forge》是一款放置型制作经营模拟游戏，在你工作时于桌面角落的小窗口中持续运转。观察自主行动的工匠们铸剑，再把剑托付给冒险者，送他们深入地下城。本作将于2026年12月7日在 Steam 发售，基本免费游玩。",
        "每位工匠拥有的不只是能力数值，还有200多种特质，以及各自的擅长领域、喜好与厌恶。你不需要逐一下达指示，只需决定交给他们的工作，工匠们便会自行选择采集、加工、锻造或休息。让谁负责哪一道工序，会改变工坊的运转方式，也会改变最终铸成的剑。特质会随着工作而成长，经验丰富的工匠还能把特质传承给弟子。",
        "所用的素材、负责的工匠、当时的心情与手艺，都会让每把剑的锋利、耐久、附魔分配与品质产生变化。刚刚铸成的剑不会立刻显露真正的价值，随着鉴定推进才会逐步揭晓。",
        "工坊之外，有8座城镇，每座城镇旁各有一座地下城。即使你没在看，魔物的躁动也每天起起落落；长期无人问津的巢穴会爬出强大的魔物，袭击邻近的城镇。能把手伸进那个世界的，只有你铸的剑。",
        "剑会托付给造访工坊的冒险者。冒险者不是工坊的员工，你无法指挥他们，也无法召他们回来，你唯一能左右的只有他们手中的剑。合乎所求的剑能陪伴冒险者走完全程，带回报酬、声望，以及成为下一把剑材料的魔物素材。如果交给冒险者的剑力量不足，他们将再也无法回到工坊。",
        "出产上等素材的3个村庄，越是回应他们的委托，情谊就越深厚，村里的商队也会运来城镇里买不到的稀有素材。在品评会上，你的剑将与师傅们的剑并列，由9位评审评定名次与特别奖。",
    ],
}

FEATURES = {
    "ja": [
        "デスクトップ常駐 — 片隅の小さなウィンドウで動き続ける工房",
        "自律する職人 — 仕事の方針だけを決め、働く様子を見守る放置型シミュレーション",
        "200種類以上の個性 — 得意分野、相性、その日の気分が仕事の出来を左右する",
        "育てて、継ぐ — 個性は働くほど育ち、弟子へ継承して代を重ねられる",
        "一本ごとに違う剣 — 素材、職人、気分、腕が、性能の配分と品質に表れる",
        "一振りに命が懸かる — 力の足りない剣は砕け、持ち主は還らず、年表に記録だけが残る",
        "動き続ける世界 — 8つの町と8つのダンジョンが、あなたが見ていない間も動く",
        "村と品評会 — 村との縁で希少な素材を得て、親方たちと剣の出来を競う",
        "長く追える目標 — 図鑑の最高記録、工房拡張ツリー、年表、Steamランキング",
        "基本プレイ無料 — DLC は職人や倉庫などの枠を足すもので、剣の強さは売らない。DLC がなくても遊べる内容は同じ",
    ],
    "en": [
        "A desktop companion — A compact workshop that keeps moving in the corner of your screen",
        "Autonomous artisans — Set the work policy and watch an idle workshop run itself",
        "Over 200 traits — Specialties, likes, dislikes, and the mood of the day shape the work",
        "Raise them, pass it on — Traits grow with work and can be inherited by apprentices across generations",
        "A different sword every time — Materials, artisans, mood, and skill show in its stats and quality",
        "A life on every blade — A weak sword breaks, its bearer never returns, and only the record remains",
        "A world that keeps moving — Eight towns and eight dungeons move on without you",
        "Villages and exhibitions — Earn rare materials through village bonds and pit your blades against master smiths",
        "Long-term goals — Codex records, a workshop expansion tree, a chronicle, and Steam leaderboards",
        "Free to play — DLC adds room (artisans, warehouse space, and more), never sword power. Everything you can do is the same without it",
    ],
    "zh": [
        "常驻桌面 — 在桌面一角的小窗口中持续运转的工坊",
        "自主行动的工匠 — 只需决定工作方针，观察他们自行工作的放置模拟",
        "200多种特质 — 擅长领域、合不合得来与当天的心情都会影响成果",
        "培养与传承 — 特质随工作成长，并能传承给弟子，代代相传",
        "每把剑都不相同 — 素材、工匠、心情与手艺，都会体现在参数分配与品质上",
        "一把剑系着一条命 — 力量不足的剑会折断，持剑者一去不返，只在年表中留下纪录",
        "不停运转的世界 — 8座城镇与8座地下城，在你没看的时候也照样变化",
        "村庄与品评会 — 凭借与村庄的情谊获得稀有素材，与师傅们比拼剑的成色",
        "值得长期追求的目标 — 图鉴最高纪录、工坊扩建树、年表与 Steam 排行榜",
        "基本免费游玩 — DLC 只增加工匠、仓库等名额，不出售剑的强度。没有 DLC，能玩的内容也完全相同",
    ],
}

DEVELOPER = {
    "ja": [
        "Nulpoyo（ぬるぽよ）。日本の会社員。本業のかたわら、個人でゲームを制作しています。",
        "放置ゲームが好きで、画面の右下でゲームが動いているだけで作業のモチベーションが上がります。その感覚そのものを形にしたくて作りました。",
        "命の重みを大きくしたのは、そのほうが渡す剣が輝くからです。自分の打った剣が冒険者の命運を握ると思えば、作るほうにも力が入ります。耐久力0の剣を渡して、冒険の途中で「あ、壊れちゃった」となる場面を想像するのも、単純に楽しそうでした。",
        "作り手としても遊び手としても「やり込めるゲーム」が好きで、放っておくと難易度が高くなりがちです。『Desktop Forge』でも、デスクトップの片隅で眺めていられる手触りと、数字を詰めていく余地の両立を狙って、バランス調整に最も時間をかけています。",
        "自分だけの職人の組み合わせを見つけて、最強の一本を打ってみてください。そしてその剣を冒険者に託し、どこまで深く潜れるか試してみてほしいです。",
    ],
    "en": [
        "Nulpoyo. A solo developer based in Japan, making games alongside a full-time office job.",
        "I love idle games. Just having one running in the bottom-right corner of my screen makes me want to keep working. I wanted to build that feeling itself.",
        "I made death matter because it makes the sword you hand over matter. If the blade you forged decides whether an adventurer comes home, you put more into forging it. And picturing someone setting out with a zero-durability sword and going \"oh — it broke\" halfway through the dungeon simply sounded fun to me.",
        "I like games with a lot to chew on — which means mine tend to end up harder than I intended. Most of the work on Desktop Forge has gone into balancing: keeping it something you can leave running at the edge of your screen, while still leaving numbers worth pushing on.",
        "Find your own combination of smiths and forge the strongest blade you can. Then hand it to an adventurer and see how deep they get.",
    ],
    "zh": [
        "Nulpoyo。在日本工作的上班族，在本职工作之余独自开发游戏。",
        "我喜欢放置游戏。只要屏幕右下角有游戏在运转，工作的干劲就会提升。我想把这种感觉本身做成一款游戏。",
        "之所以让生命的分量这么重，是因为这样交出去的剑才会闪耀。想到自己铸的剑掌握着冒险者的命运，铸剑时也会更加投入。想象把耐久为0的剑交给冒险者，在冒险途中“啊，坏掉了”的场面，也单纯觉得很有趣。",
        "无论作为开发者还是玩家，我都喜欢“值得深入钻研的游戏”，一不留神难度就会变高。在《Desktop Forge》中，我也力求兼顾“能在桌面一角静静观看”的手感与“值得钻研数值”的空间，在平衡调整上花了最多的时间。",
        "请找到属于你自己的工匠组合，铸出最强的一把剑。然后把它托付给冒险者，看看他们能潜入多深。",
    ],
}

USAGE = {
    "ja": "本プレスキットに含まれる画像・動画・テキストは、記事・動画・配信でのご使用が自由です。実況・収益化を含む配信も許可しています。事前・事後のご連絡は不要です。特定の場面のキャプチャや追加の素材が必要でしたら、お気軽にお申し付けください。",
    "en": "All assets in this press kit are free to use in articles, videos and streams, including monetized content. No permission or notification needed. If you need a specific scene captured or a different asset, just ask.",
    "zh": "本资料包中的图片、视频与文字，可自由用于报道、视频与直播，包括实况与盈利性内容。无需事先或事后联系。如需特定场景的截图或其他素材，欢迎随时联系。",
}

CONTACT = {
    "ja": [("開発", "Kotatsu Games（個人開発）"), ("メール", EMAIL)],
    "en": [("Developer", "Kotatsu Games (solo)"), ("Email", EMAIL)],
    "zh": [("开发", "Kotatsu Games（个人开发）"), ("邮箱", EMAIL)],
}

# スクリーンショット：(手元の名前, プレスキットの名前, 日, 英, 中)。並びはストアの表示順。
SHOTS = [
    ("01_デスクトップ常駐", "01_desktop", "作業の傍らで、デスクトップの隅に", "Running at the edge of your desktop while you work", "工作时，在桌面一角运转"),
    ("02_工房作業", "02_workshop", "仕事を任せると、職人が自分で動く", "Assign the work, and the artisans move on their own", "分配好工作，工匠们便会自行行动"),
    ("03_倉庫と鍛冶場", "12_forge", "倉庫の素材が、鍛冶場で剣になる", "Materials from the warehouse become a sword at the forge", "仓库里的素材，在锻造台化作一把剑"),
    ("04_職人詳細", "05_person_detail", "能力、個性、相性。職人はひとりずつ違う", "Stats, traits and affinities — no two artisans alike", "能力、特质与合得来的倾向，每位工匠都不相同"),
    ("05_継承", "13_inheritance", "育てた個性を、弟子へ継承する", "Passing a seasoned artisan's traits on to an apprentice", "把培养出的特质传承给弟子"),
    ("06_ダンジョンへ送る", "04a_adventure_destination", "ダンジョンを選び、冒険者に剣を託す", "Choosing a dungeon and handing a sword to an adventurer", "选择地下城，把剑托付给冒险者"),
    ("07_訃報", "04c_adventure_death", "訃報。冒険者は、還らないこともある", "Some adventurers never come back", "讣告。冒险者有时再也回不来"),
    ("08_鑑定", "03_appraisal", "いろいろな剣と、鑑定で明らかになる値", "A warehouse of swords, and appraisal revealing their worth", "各式各样的剑，以及鉴定揭晓的价值"),
    ("09_冒険ログ", "04b_adventure_log", "冒険ログ。剣がどう戦ったかが返ってくる", "The adventure log: how your blade fared", "冒险日志：你的剑表现如何"),
    ("10_村の隊商", "14_caravan", "村の隊商が、希少な素材を運んでくる", "A village caravan brings rare materials", "村庄的商队运来稀有素材"),
    ("11_品評会", "15_exhibition", "品評会。親方たちと剣の出来を競う", "Exhibitions: pit your blades against master smiths", "品评会：与师傅们比拼剑的成色"),
    ("12_ハグレ", "16_stray", "放っておいた巣から、強い魔物が出てくる", "A den left alone lets something strong crawl out", "无人问津的巢穴，会爬出强大的魔物"),
]

# ループ動画：(手元の名前, プレスキットの名前, 日, 英, 中, 横いっぱい)
LOOPS = [
    ("工房が動く", "loop_workshop", "働く職人と、剣が育つ鍛冶場", "Artisans at work, and a sword taking shape at the forge", "工作中的工匠，与逐渐成形的剑", False),
    ("職人のステータス", "loop_traits", "2人の職人の能力・個性・相性", "Two artisans' stats, traits and affinities", "两位工匠的能力、特质与合得来的倾向", False),
    ("鑑定", "loop_appraisal", "型の違う2本の剣を鑑定する", "Appraising two different swords", "鉴定两把类型不同的剑", False),
    ("品評会", "loop_exhibition", "品評会の結果発表", "Exhibition results", "品评会的结果揭晓", False),
    ("世界図", "loop_world_map", "見ていない間も動き続ける世界", "A world that keeps moving without you", "你没在看时也不停运转的世界", True),
]

STEAM_LANG = {"ja": "japanese", "en": "english", "zh": "schinese"}
# プレスキット側の言語の付け方。英語は付けない（旧版からの URL を保つ）。
SUFFIX_LOOP = {"ja": "_ja", "en": "", "zh": "_zh"}
TRAILER_FILE = {"ja": "DesktopForge_Trailer_ja.mp4", "en": "DesktopForge_Trailer.mp4", "zh": "DesktopForge_Trailer_zh.mp4"}
RELEASE = "https://github.com/xz585a/desktop-forge-presskit/releases/download/assets/"

# ロゴ・カプセル：(プレスキットの名前, 手元の v31 の名前, 日本語版があるか, 日, 英, 中)
BRANDING = [
    ("logo_1280x720", "desktop_forge_logo_library_1280x720_v31", True, "ロゴ（透過 PNG、1280×720）", "Logo (transparent PNG, 1280×720)", "标志（透明 PNG，1280×720）"),
    ("capsule_main_1232x706", "desktop_forge_capsule_main_1232x706_v31", True, "キーアート / メインカプセル（1232×706）", "Key art / main capsule (1232×706)", "主视觉 / 主胶囊图（1232×706）"),
    ("capsule_header_920x430", "desktop_forge_capsule_header_920x430_v31", False, "ヘッダーカプセル（920×430）", "Header capsule (920×430)", "页眉胶囊图（920×430）"),
    ("capsule_vertical_748x896", "desktop_forge_capsule_vertical_748x896_v31", False, "縦型カプセル（748×896）", "Vertical capsule (748×896)", "竖版胶囊图（748×896）"),
    ("capsule_library_600x900", "desktop_forge_capsule_library_600x900_v31", False, "ライブラリカプセル（600×900）", "Library capsule (600×900)", "库胶囊图（600×900）"),
    ("capsule_small_462x174", "desktop_forge_capsule_small_462x174_v31", False, "小型カプセル（462×174）", "Small capsule (462×174)", "小胶囊图（462×174）"),
    ("hero_3840x1240", "desktop_forge_hero_3840x1240_v31", False, "ヒーローバナー（3840×1240）", "Hero banner (3840×1240)", "主横幅（3840×1240）"),
]

# ページの見出しやボタンの文言。
UI = {
    "lang_name": {"ja": "日本語", "en": "English", "zh": "中文"},
    "nav_trailer": {"ja": "トレーラー", "en": "Trailer", "zh": "预告片"},
    "nav_about": {"ja": "概要", "en": "About", "zh": "概要"},
    "nav_media": {"ja": "素材", "en": "Media", "zh": "素材"},
    "nav_downloads": {"ja": "ダウンロード", "en": "Downloads", "zh": "下载"},
    "nav_contact": {"ja": "連絡先", "en": "Contact", "zh": "联系方式"},
    "trailer_lead": {
        "ja": "日本語版・英語版・中国語版の3本があり、字幕とゲーム内の表示がそれぞれの言語です。上の言語切り替えで入れ替わります。",
        "en": "Available in English, Japanese and Chinese — subtitles and in-game UI match each language. Use the language switch above.",
        "zh": "提供中文、英文与日文三个版本，字幕与游戏内界面均为对应语言。可通过上方的语言切换更换。",
    },
    "steam_button": {"ja": "Steam ストアページ", "en": "Steam page", "zh": "Steam 商店页面"},
    "trailer_download": {"ja": "トレーラー mp4", "en": "Trailer mp4", "zh": "预告片 mp4"},
    "about": {"ja": "概要", "en": "About", "zh": "概要"},
    "features": {"ja": "特徴", "en": "Key features", "zh": "特色"},
    "facts": {"ja": "製品情報", "en": "Fact sheet", "zh": "产品信息"},
    "developer": {"ja": "開発者", "en": "Developer", "zh": "开发者"},
    "shots": {"ja": "スクリーンショット", "en": "Screenshots", "zh": "截图"},
    "shots_lead": {
        "ja": "一覧は表示用の縮小版です。<strong>クリックすると無加工の原寸（1920×1080）が開きます。</strong>日本語・英語・中国語の UI を用意しており、上の言語切り替えで入れ替わります。",
        "en": "The grid shows downscaled previews. <strong>Click any shot for the unmodified original (1920×1080).</strong> Japanese- and Chinese-UI versions are available too — use the language switch above.",
        "zh": "列表中为缩小的预览图。<strong>点击即可打开未经加工的原图（1920×1080）。</strong>提供中文、英文与日文界面版本，可通过上方的语言切换更换。",
    },
    "loops": {"ja": "ループ動画", "en": "Loops", "zh": "循环视频"},
    "loops_lead": {
        "ja": "音声のない短い動画です。記事や投稿にそのままお使いいただけます。UI の言語は上の言語切り替えで入れ替わります。GIF 版が必要な場合はご連絡ください。",
        "en": "Short silent loops, free to embed as-is. The UI language follows the switch above. Ask if you need them as GIFs.",
        "zh": "无声的短视频，可直接用于报道与投稿。界面语言随上方的语言切换而变化。如需 GIF 版本，请与我们联系。",
    },
    "download": {"ja": "ダウンロード", "en": "download", "zh": "下载"},
    "branding": {"ja": "ロゴ・キーアート", "en": "Logo &amp; key art", "zh": "标志与主视觉"},
    "branding_lead": {
        "ja": "Steam 用に書き出した原寸です。ロゴは背景が透過した PNG。ロゴとメインカプセルは日本語版もあります。クリックで原寸が開きます。",
        "en": "Originals as exported for Steam. The logo is a PNG with a transparent background. Click for the full-size file.",
        "zh": "为 Steam 导出的原尺寸图片。标志为透明背景的 PNG。点击即可打开原图。",
    },
    "downloads": {"ja": "ダウンロード", "en": "Downloads", "zh": "下载"},
    "zip_button": {"ja": "一括ダウンロード zip", "en": "Full press kit, zip", "zh": "完整资料包 zip"},
    "usage": {"ja": "素材の利用について", "en": "Usage permission", "zh": "素材使用许可"},
    "contact": {"ja": "連絡先", "en": "Contact", "zh": "联系方式"},
    "contact_note": {
        "ja": "追加のスクリーンショットや、特定の場面の撮影などは、上記メールへお気軽にご連絡ください。",
        "en": "Extra screenshots and custom captures are available on request — just email me.",
        "zh": "如需更多截图或特定场景的拍摄，欢迎通过上方邮箱联系。",
    },
}

# 一括ダウンロードの中身の説明。{shots} などは build.py が数えて埋める。
ZIP_LEAD = {
    "ja": "zip にはスクリーンショット{shots}枚（1920×1080 PNG、日本語・英語・中国語 UI 各{scenes}場面）、ループ動画{loops}本（{loop_scenes}場面 × 3言語）、ロゴとカプセル画像{branding}点、ファクトシート（日英中）が入っています。トレーラーは容量が大きいため別ダウンロードです。",
    "en": "The zip contains {shots} screenshots (1920×1080 PNG — {scenes} scenes with English, Japanese and Chinese UI), {loops} short loops ({loop_scenes} scenes × 3 languages), the logo and capsule images ({branding} files), and the fact sheets in all three languages. The trailers are separate downloads.",
    "zh": "zip 中包含截图 {shots} 张（1920×1080 PNG，{scenes} 个场景 × 中英日三种界面）、循环视频 {loops} 个（{loop_scenes} 个场景 × 3 种语言）、标志与胶囊图 {branding} 张，以及中英日三种语言的产品资料。预告片体积较大，请另行下载。",
}

# ファクトシート（txt）の見出しと、ページ以外で使う行。
SHEET = {
    "ja": {"title": "Desktop Forge — ファクトシート（日本語）", "sections": ["製品情報", "概要", "特徴", "開発者", "素材の利用許諾", "連絡先"],
           "presskit": "プレスキット", "trailer": "トレーラー", "trailer_value": "プレスキットのページで再生・ダウンロードできます"},
    "en": {"title": "Desktop Forge — Fact Sheet (English)", "sections": ["FACT SHEET", "ABOUT", "KEY FEATURES", "DEVELOPER", "USAGE PERMISSION", "CONTACT"],
           "presskit": "Press kit", "trailer": "Trailer", "trailer_value": "Watch or download it on the press kit page"},
    "zh": {"title": "Desktop Forge — 产品资料（简体中文）", "sections": ["产品信息", "概要", "特色", "开发者", "素材使用许可", "联系方式"],
           "presskit": "资料包", "trailer": "预告片", "trailer_value": "可在资料包页面观看或下载"},
}
