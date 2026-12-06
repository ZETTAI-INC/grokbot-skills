# 情報源の一覧

確認日：2026-11-13（Asia/Tokyo）。すべてこの日に本文を取得し、実在を確かめた。X の数値は取得時点のいいね数とブックマーク数である。

## スキル・公式資料（S）

| 番号 | タイトル | URL | 一行要約 |
| --- | --- | --- | --- |
| S1 | Prompting for frontend aesthetics（Claude Cookbook） | https://platform.claude.com/cookbook/coding-prompting-for-frontend-aesthetics | モデルは無難な出力に寄るので、書体・色・動き・背景を個別に指示し、Inter や白地の紫グラデなどの既定を名指しで避けさせる |
| S2 | frontend-design SKILL.md（anthropics/skills） | https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md | 生成デザインの5つの型（クリーム地とテラコッタ、黒地に蛍光、新聞風、SaaSカード、英字ラベルや矢印などの飾り）を挙げ、計画を立てて定番に近い部分を直してから作る手順 |
| S3 | Impeccable craft-floor.md | https://github.com/pbakaus/impeccable/blob/main/.agents/skills/impeccable/reference/craft-floor.md | 品質の下限（コントラスト・余白・字間・状態・ブラウザ既定部分）と、カード・グラデ文字・ガラス・絵文字アイコンなどの既定の一覧。見出し上のラベルだけは例外なしの禁止 |
| S4 | Web Interface Guidelines（vercel-labs） | https://github.com/vercel-labs/web-interface-guidelines | キーボード操作・フォーカス・reduced-motion・transition: all 禁止・光学的な位置合わせ・全状態の設計など、操作と実装の細かい規則 |
| S5 | taste-skill copy-tells.md | https://github.com/Leonxlnx/taste-skill/blob/main/skills/taste-skill/references/copy-tells.md | AI の文章の型（禁止語、定型句、作り話の細部、数字の帯、対比の多用、美徳語）と直し方。1つでは判定せず、集まりを見る |
| S6 | taste-skill README | https://github.com/Leonxlnx/taste-skill | 業種を分類して配色と書体を割り当て、本物の写真と製品画面を使い、1440・1024・768・390px で実ブラウザ検査をする手順 |
| S7 | Hallmark README（Nutlope/hallmark） | https://github.com/Nutlope/hallmark | 50のテーマから3つを提案し、写真や数字を依頼主に求め、8つの幅でAIっぽさを検査する。下限・反射・仕上げの3段階で判定する |
| S8 | Impeccable README | https://github.com/pbakaus/impeccable | 24のコマンドと62の検出ルール。Inter、紫から青のグラデ、カードの入れ子、色付き背景のグレー文字などを LLM なしで検出する |
| S9 | Slop（Impeccable 公式サイト） | https://impeccable.style/slop | 年ごとのAIっぽさ（2022年紫グラデ、2025年クリーム、2026年黒枠）と、色・文字・レイアウト・動き・文章・画像の検出項目の一覧 |
| S10 | 「AIっぽいサイト」を卒業する（OTO dESIGN たけぞう、note） | https://note.com/oto_take/n/n09027101acc5 | 日本語サイトの AI 感チェック10項目、値のばらつきを数える計測スクリプト、DESIGN.md テンプレート、日本語の文字組みの目安 |
| S11 | 「AIっぽいデザイン」はなぜ消えないのか（Qiita） | https://qiita.com/jinxin4869/items/0e72c0b925b75f1c28c9 | Impeccable の手順を読み解き、同じ依頼で4通り作って比較。検出件数は差が小さく、「製品名を差し替えても成立するか」で差が出た |
| S12 | unslop README（heydamir/unslop） | https://github.com/heydamir/unslop | AIっぽさを先に一覧にし、方向を決めてから余白・色・アイコン・文章・書体・レイアウトの順に直すスキル |

## X の投稿（X）

| 番号 | 投稿 | URL | 一行要約 |
| --- | --- | --- | --- |
| X1 | @revolvtech AIっぽさを感じるポイント18選（104 / 120） | https://x.com/revolvtech/status/2111680621424918863 | 紫グラデ、角丸カード3列、絵文字アイコン、英字ラベル、根拠のない実績数字、単語途中の改行、英数字の浮き、具体性のないコピーやCTAなど18項目を画像で整理 |
| X1 | @revolvtech AIっぽさをなくす方法10選（235 / 232） | https://x.com/revolvtech/status/2112098930825773098 | 改行、見出しのメリハリ、余白の強弱、英数字、字間、写真の光、質感、構図、コピー、CTA の10の直し方 |
| X1 | @revolvtech AIっぽいデザインになる3つの理由（27 / 19） | https://x.com/revolvtech/status/2111623282420277383 | 平均に寄る、決めていない部分が既定値で埋まる、文字を絵として描く |
| X2 | @codeSudee（1 / 0） | https://x.com/codeSudee/status/2118025487498842303 | AI の LP は Inter、紫グラデ、機能カード、「Sarah, founder」の推薦文 |
| X3 | @pentaclay（3 / 3） | https://x.com/pentaclay/status/2111434556163408279 | HN や YC で「同じAIのLP」は信用されないという声。本物の画面を見せ、裏付けのある数字だけを使い、実名の顧客は許可を得る |
| X4 | @denizdoingstuff（13 / 3） | https://x.com/denizdoingstuff/status/2114407641963237633 | lucide だらけ、shadcn 既定のグレー、全部 Inter、同じグラデのヒーロー、記憶に残る細部がない |
| X5 | @jagu_builds（0 / 0） | https://x.com/jagu_builds/status/2116762530345336869 | クリーム地、Inter、中央寄せヒーロー、紫グラデのボタンは既定値の問題。frontend-design スキルの紹介 |
| X6 | @reshax0（1 / 0） | https://x.com/reshax0/status/2119783865296544068 | 紫グラデ、1語だけ色違いの見出し、New のピル、Fast・Secure・Simple の3カード、きらきらアイコン、全部ふわっと出る。4つ以上でAIっぽい |
| X7 | @koder_dev（81 / 49） | https://x.com/koder_dev/status/2117557900118012105 | S11 の紹介。「避ける工夫が翌年の定番になる」、紫グラデからクリーム、太い黒枠への流れ |
| X9 | @omoalhajaabiola（引用元の投稿） | https://x.com/omoalhajaabiola/status/2116479004484026620 | AI の文章の型として「not only X but Y」「rather than」などを挙げる |
| X10 | @iavinashtr（16 / 3） | https://x.com/iavinashtr/status/2118668402663510520 | 見出しは初見の人が5秒で分かるように、「Get started」より良いボタン文言、まだできないことを正直に1行、など8つのプロンプト |

X8 は欠番。

## 参考にしたが本文には使っていないもの

| タイトル | URL | 一行要約 |
| --- | --- | --- |
| @naka_1717 デザイン系リポジトリ7個（416 / 580） | https://x.com/naka_1717/status/2116758858056245495 | UI UX Pro Max、Impeccable、Framelink Figma MCP、React Bits、GSAP Skills などの紹介 |
| @masa_okamura108 unslop の紹介（9 / 8） | https://x.com/masa_okamura108/status/2117445245055160481 | unslop を日本語で紹介 |
| @Fd_Fmif（0 / 0） | https://x.com/Fd_Fmif/status/2113082736877633831 | 書体や配色の小手先の調整だけでは消えず、構成から見直す必要がある場合がある |
| @DesignOto（S10 の告知） | https://x.com/DesignOto/status/2115500177838719066 | S10 の note の告知 |

## 追加（2026-11-30）

| 番号 | タイトル | URL | 一行要約 |
| --- | --- | --- | --- |
| X11 | コンドウハルキ @halukik_0520「【永久保存版】AIっぽいデザインの直し方。バレる9つのポイントと、直すスキル」（いいね103 / ブックマーク181、取得時点） | https://x.com/halukik_0520/status/2127016530777084013 | AIっぽさは決めていない所が出ること。①紫青グラデ ②ガラスと光 ③絵文字アイコン ④意味のないバッジと英字 ⑤どの画面にも書ける言葉 ⑥極太で詰まった文字 ⑦ばらばらの余白 ⑧同じ形のカード ⑨色に意味のないグラフ。先に診断してから直す。スキル本体はLINE配布で未取得。着想元は unslop（CC BY 4.0） |

スキル：ai-ppoi-keshi

| X12 | タツ @tatsu_studio「AIでワンランク上のサイトを作りたい人へ。素材サイトを7個」（取得時点 いいね33 / ブックマーク60） | https://x.com/tatsu_studio/status/2126889430552289491 | ①21st.dev ②React Bits ③Aceternity UI ④Magic UI ⑤Unicorn Studio ⑥Spline ⑦getdesign.md。使い方と⑤〜⑦はリプ欄。スキル：site-sozai-7。本文控え：/home/box/agent-data/workflows/site-sozai-7/SOURCE.txt |

## 追加（2026-12-01）

| 番号 | タイトル | URL | 一行要約 |
| --- | --- | --- | --- |
| X13 | @athrix_codes「The 6 fonts behind almost every clean product you've seen this year.」 | https://x.com/athrix_codes/status/2127262050686841286 | Instrument Serif（SERIF）・General Sans（GROTESK）・Geist（UI）・Satoshi（GEOMETRIC）・Cal Sans（DISPLAY）・Inter（TEXT）の6枚。デザイナー・ウェイト・ライセンスつき。画像：refs/2026-12-01-fonts-palettes/font-01〜06.jpg |
| X14 | @Palakonweb「Palletes i absolutely love.」 | https://x.com/Palakonweb/status/2127380686395056415 | Sage Green・Baby Blue・Lavender Mist・Mint Breeze・Rose Blush・Sage Meadow・Indigo Dusk・Lavender Haze・Amber Glow の9枚（全10枚中、04は投稿にない）。50〜900 の HEX つき。OKLCH が全枚同じ値などで、AI生成の可能性が高い。画像：refs/2026-12-01-fonts-palettes/palette-01〜09.jpg |

| X15 | niko. @nikosolenne「5 librerías de UI/UX que acaban con los diseños chapuceros」（取得時点 いいね72 / ブックマーク62） | https://x.com/nikosolenne/status/2127522229487546738 | ①Modulify（https://modulify.ai/ ）②Modulify Templates（https://modulify.ai/templates ）③Wedoflow（https://www.wedoflow.com/ ）④Landdding（https://landdding.com/ ）⑤Motion in Design（https://motionin.design/ ）。整理：<KNOWLEDGE_DIR>/curated-ui-libraries.md |

## 追加（2026-12-03）

| 番号 | タイトル | URL | 一行要約 |
| --- | --- | --- | --- |
| X16 | 塚本 賢志 @kensy_tsukamoto「最近、見た目が好きだった採用サイト10選。」（取得時点 いいね811 / ブックマーク490 / 表示35,909） | https://x.com/kensy_tsukamoto/status/2128076039599624303 | ①TYO ②LANDIC ③コクヨ ④越前信用金庫 ⑤三和交通 ⑥サンベルクス ⑦Goodpatch ⑧博報堂 ⑨カオナビ ⑩トヨタ名古屋教育センター。投稿者本人のリプに公式URLとLANSO比較ページあり。社長が「こういうのがいけてるサイト」として共有。整理：<KNOWLEDGE_DIR>/curated-recruit-10-kensy.md ／ 画像：refs/x16-recruit-10/01.jpg〜10.jpg |
