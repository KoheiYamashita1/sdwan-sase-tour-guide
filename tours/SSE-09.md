# SSE-09 拠点の SaaS の通信を、ゲートウェイの拠点から CSA に出す（Cloud OnRamp for SaaS）

- 時間: 15 分 / 前提: SSE-01、BASE-06 / 使う画面: SD-WAN Manager、ポータルの説明（CSA の画面のサンプル）
- 区分: 任意

## 目的

Cloud OnRamp for SaaS は、拠点から SaaS への出口を、SD-WAN が測った品質で選ぶ機能です。出口には、拠点から直接出る道のほかに、別の拠点（ゲートウェイ）を通って出る道を選べます。
CSA へのトンネルを持たない site-171 の Dropbox の通信が、SD-WAN のトンネルで site-173 に行き、site-173 から Cisco Secure Access（CSA）へのトンネルで出る様子を見ます。
対象のアプリは Dropbox だけです。ほかの通信は、これまでどおり site-171 から直接出ます。

## 流れ

| 手順 | やること | 確認すること | 確認 |
|---|---|---|---|
| 1 入れる前の出口 | 説明を読む（Cloud OnRamp for SaaS を入れる前の、site-171 の端末 VM から見た送信元） | — | クイズ（入れる前の送信元） |
| 2 Policy Group を見る | **Configuration** > **Policy Groups** で `COR-CL` と `COR-GW` の行をクリックし、右側の **Deployment** の **Associated** を見る。Deploy の画面のサンプルを読む | `COR-CL` が C8KV-171 に、`COR-GW` が C8KV-173 に付いている | 自己申告 |
| 3 Cloud OnRamp for SaaS の画面 | **Configuration** > **Cloud OnRamp** > **Cloud OnRamp for SaaS** を開き、**Sites** の SITE_171 と SITE_173 をクリックして Dropbox の行を見る | SITE_171 は gateway で 17.1.1.3、SITE_173 は local で Tunnel16000001 | クイズ（gateway の意味） |
| 4 CSA の側から見る | 説明を読む（CSA のトンネルグループと Activity Search のサンプル） | — | クイズ（Activity Search の Source） |
| 5 トンネルが落ちたとき | 説明を読む（site-173 のトンネルを止めたときの結果） | — | クイズ（2 本とも落ちたとき） |

## 補足

- 体験用のアカウントは SD-WAN Manager の読み取り専用です。Deploy はできません
- 手順 3 で none や空の表のときは、少し待ってから開き直します。AWS の拠点を起動した直後は、値がそろうまで 5 分ほどかかります
- 手順 4 の CSA の画面のサンプル（トンネルグループの一覧と Activity Search）は 2026-12-04 に撮ったものです
- `COR-GW` にも CSA へのトンネルの部品が入っているので、SSE-01 で見る CSA のトンネルグループは、C8KV-172 と C8KV-173 の 2 つになります
