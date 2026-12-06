---
name: design-md
description: 案件ごとの見た目（色・フォント・角丸・余白）を DESIGN.md という1ファイルに書き残すとき。エージェント間で見た目をそろえたい、トークンを Tailwind や CSS変数に出したい場面。
---
# design-md（見た目の仕様ファイル）

- 出典：https://github.com/google-labs-code/design.md（Google Labs）
- ライセンス：Apache-2.0
- スター数：28,947（2026-11-19 GitHub APIで確認）。CLI は @google/design.md 0.4.x（アルファ段階の版番号）。
- 公式のSKILL.mdは無い（リポジトリ内の .agents/skills は開発用で、使わない）。この説明は仕様書（FULL.md）と箱での試験から書いた。
- 道具の扱い。2〜4個の数には入れない。

## 何をするか
DESIGN.md = 先頭にYAMLでトークン（colors / typography / rounded / spacing）、本文に「なぜその値か」の文章。見本は references/example-DESIGN.md。

## 手順（1案件1ファイル）
1. 土台スキルで方向が決まったら、案件フォルダに DESIGN.md を書く。色は leonardo-colors で比を確かめた値を入れる。
2. 検査：`npx @google/design.md lint DESIGN.md`（箱で動作確認済み。見本で error 0 / warning 0）。
3. 書き出し：`npx @google/design.md export --format css-tailwind DESIGN.md` → Tailwind v4 の `@theme` が出る。ほかに `css-vars`、`json-tailwind`、`dtcg`。
4. 実装中は DESIGN.md の値だけを使う。直書きの色やpxを足さない。変えるときは DESIGN.md を先に直す。
5. 版を変えたら `design.md diff 旧 新` で差を見る。

## 自社のサイトで守ること（例。自社ルールに置き換える）
- 本文のフォントに BIZ UD を指定しない（資料用）。日本語の見出しと本文は、案件に合う和文フォントを選ぶ。
- 紫→青のグラデ、同じ形のカードの並びを仕様に書かない。「やらないこと」を本文の節に書いておく。
- 文章は nihongo と yomiyasu-rules を通す。

## 注意
- 仕様はまだ変わる版。lint がエラーを出したら、FULL.md の仕様を読んで直す。
- DESIGN.md は方向を決めない。方向は土台スキルが決め、これは記録して固定する道具。
