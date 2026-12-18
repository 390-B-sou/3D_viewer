# 物の機能宣言ルール v0（item_controller）

GLBに「この物は何ができるか」を書いておく決まりです。**宣言があるGLBだけが機能を持ちます**。無ければただの置物で、推測はしません。

## 置き場所
`asset.extras.controller`（GLBのJSON部分、1か所だけ）。書き込みは `add_controller.py`、読み取りと実行は `item_controller.js`。

## 項目
| 項目 | 内容 |
|---|---|
| `name` / `kind` | 物の名前（LLMとUIに出る）／種類（任意） |
| `default` | 最初の状態のid |
| `states` | 状態ごとの見た目（下記）。1つ以上必須 |
| `actions` | 操作の一覧。1つ以上必須。LLMとUIに見える |
| `params` | 数値つまみ（任意） |
| `flicker` | 揺らぎ（任意） |

**states.<id>**：`label`（表示名）、`nodes`（ノード名→表示true/false）、`emissive`（材質名→発光の倍率）、`light`（点光源：`at`=置く位置の基準ノード、`intensity`、`color`、`distance`＝**物の高さの何倍まで届くか**、`decay`）。

**actions[]**：`id`（機械用）、`label`（人とLLM用。例「光る」）、`aliases`（言い換え。LLMの言い回しの揺れを吸収）、`to`（行き先の状態）、`set`（つまみを一緒に動かす場合 `{"brightness":1}`）。

**params[]**：`id`、`label`、`min`、`max`、`default`、`scales`（`"emissive"` `"light"` のうち、この値を倍率として掛ける対象）。

**flicker**：`nodes`（揺らす炎ノード）、`scale`（拡縮の幅）、`tilt`（傾き）、`light`（光の揺れ幅）、`speedParam`（速さにするつまみのid。0で止まるが消えない）、`pivot`（任意。省略すると形の底の中心が支点＝根元から揺れる）。

## 守ること
- ノード名と材質名はGLB内で**一意**にする（宣言は名前で参照する）。
- 状態は「見た目の最終形」を書く。切り替えの途中経過は書かない（光は自動でふわっと変わる）。
- 宣言に誤りがあれば、読み込み時にエラー表示して機能なしになる（描画はそのまま）。
- 実行時の読み取りが返す説明：`ランタン(id=lantern) 今:消灯 操作: 光る[on](灯す・点灯…) / 灯りを消す[off](…) つまみ: 明るさ[brightness] 0〜2(今1)`。これがそのままLLMへのカタログになる。

## 最小の例（ランタン）
`lantern_controller.json` を参照。`python add_controller.py in.glb lantern_controller.json out.glb`
