# BASE-06 SD-WAN の Policy Group で通信の行き先を決める

- 時間: 10 分 / 前提: BASE-01 / 使う画面: SD-WAN Manager
- 区分: 必須

## 目的

Configuration Group は機器の設定を組み立てるもの（BASE-01）、Policy Group は機器を通る通信をどう扱うかを決めるものです。
AWS の site-172 のルータ（C8KV-172）に付いている Policy Group `SHOW-AWS-SIA` を開き、CORP（VPN 10）のインターネット向けの通信を CSA へのトンネルに向ける Policy の読み方を確かめます。
CSA へのトンネルが実際に張られている様子と CSA の画面は、あとの SSE-01 で見ます。

## 流れ

| 手順 | やること | 確認すること | 確認 |
|---|---|---|---|
| 1 Policy Group を開く | **Configuration** > **Policy Groups** で `SHOW-AWS-SIA` を開く。付いている機器は、行をクリックして開き、右側の Associated の「1 device」を押して開く（押せないときは、その右側の何も書かれていない場所をクリック） | Application priority と Secure Internet Access の 2 つの部品。付いている機器は C8KV-172 の 1 台 | 自己申告 |
| 2 通信を CSA に向ける Policy | Application Priority の表を読む | — | クイズ（CSA のトンネルに向けているもの） |

## 補足

- 体験用のアカウントは読み取り専用です。どこを押しても設定は変わりません
- 一覧には `COR-CL`（C8KV-171）と `COR-GW`（C8KV-173）も並びます。Cloud OnRamp for SaaS 用の Policy Group で、中身は SSE-09 で見ます
- Policy は SD-WAN Controller（vSmart）からデータポリシーとして site-172 にだけ配られます。経路を書き換えるのではなく、データポリシーで通信を CSA に向けています
