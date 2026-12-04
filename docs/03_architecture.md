# 構成

![ショーケースの全体の構成](../images/tour-overview.svg)

ツアーの手順の挿絵は、この図のうちその手順で見るところだけを橙で囲んだものです。

## 全体のつながり

```mermaid
flowchart LR
  V[体験者のブラウザ] --> P[体験ポータル]
  V --> M[SD-WAN Manager]
  V -->|クライアントレス ZTNA| Z[CSA の ZTNA の入口]
  Z -->|Resource Connector が中継| S[site-172 の席 Windows]
  subgraph SDWAN[SD-WAN（AWS）]
    M --- C[SD-WAN Controller / Validator]
    R1[C8KV-171 site-171] --- R2[C8KV-172 site-172]
    R2 --- R3[C8KV-173 site-173]
    R1 --- R3
  end
  S --> R2
  R2 -->|SIA の IPsec トンネル| CSA[Cisco Secure Access]
  R3 -->|SIA の IPsec トンネル（SSE-09）| CSA
  CSA --> I[インターネット]
  SCC[Security Cloud Control] -.組織にまとめて見る.- CSA
  SCC -.- R1
```

## 拠点とルータ

拠点は AWS 上に 3 つあり、それぞれ C8000v のルータが 1 台です。WAN はインターネット 1 本です。
AWS の site-171〜173 は、物理のルータの拠点 site-71（データセンター）、site-74（大規模拠点）、site-73（中規模拠点）の「型」に見立てたものです（171 = データセンター、172 = 大規模拠点、173 = 中規模拠点）。物理の機器ではなく、各拠点 1 台のルータなので、物理の 2 台構成そのままではありません。

| 拠点 | 型 | ホスト名 | System IP | WAN の color | LAN（CORP、VPN 10） |
|---|---|---|---|---|---|
| site-171 | データセンター | C8KV-171 | 17.1.1.1 | biz-internet | 10.171.10.0/24 |
| site-172 | 大規模拠点 | C8KV-172 | 17.1.1.2 | biz-internet | 10.172.10.0/24 |
| site-173 | 中規模拠点 | C8KV-173 | 17.1.1.3 | biz-internet | 10.173.10.0/24 |

- 3 拠点のどの 2 つの間にも SD-WAN のトンネルがある、フルメッシュの形です
- 各拠点の LAN に端末 VM（10.<site-id>.10.100）があります。体験者は使いません
- 物理のルータの拠点（site-71、73、74）もありますが、いまは保留中です。BASE-01 は site-74 の Configuration Group `SHOW-LARGE` を見ます

## サービス側の VPN

| VPN | 番号 | 用途 |
|---|---|---|
| INFRA | 1 | 基盤（管理） |
| CORP | 10 | 社員。AWS の 3 拠点の LAN に出している |
| IOT | 20 | IoT 機器 |
| GUEST | 30 | ゲスト。AWS の拠点では site-172 だけ LAN（10.172.30.0/24）に GUEST の席を置き、CSA に送っている（SSE-04） |

LAN のアドレスは `10.<site-id>.<VPN 番号>.0/24` で決めています。

## 体験者の席

| 席 | アドレス | 置き場所 |
|---|---|---|
| seat-172-1 | 10.172.10.101 | site-172 の CORP |
| seat-172-2 | 10.172.10.102 | site-172 の CORP |
| seat-172-3 | 10.172.10.103 | site-172 の CORP |
| seat-172-1-guest | 10.172.30.101 | site-172 の GUEST |
| seat-172-2-guest | 10.172.30.102 | site-172 の GUEST |
| seat-172-3-guest | 10.172.30.103 | site-172 の GUEST |

- 席は Windows で、ポータルが体験者に 1 人 1 つ割り当てます。GUEST の席は CORP の席と組で、SSE-04 で使います（Duo の利用者は CORP の席と同じ）
- 体験者は CSA のクライアントレス ZTNA を使い、手元のブラウザから RDP で席に入ります。ログインは Duo（席ごとの共有の利用者）と、席の Windows の利用者 `visitor` の 2 回です
- 席のインターネット向けの通信は、C8KV-172 から CSA への IPsec のトンネル（SIA）を通り、CSA の Web のルールで検査されます

## 通信の道

| 通信 | 道 | 見るツアー |
|---|---|---|
| 拠点どうし（例: site-171 の端末から site-172 の席） | SD-WAN のトンネル（BFD で品質を測る） | BASE-02、BASE-04 |
| site-172 の CORP からインターネット | C8KV-172 から CSA への SIA のトンネル。トンネルが使えないときは拠点から直接（NAT） | BASE-06、SSE-01、SSE-03、BASE-04 |
| site-172 の GUEST からインターネット | CORP と同じ SIA のトンネル。ルータが VPN 30 の番号を付けて CSA に渡す | SSE-04 |
| site-171 の Dropbox（Cloud OnRamp for SaaS） | SD-WAN のトンネルで site-173 に行き、C8KV-173 から CSA への SIA のトンネルで出る。site-173 に使える出口が無いときは、site-171 から直接（NAT） | SSE-09 |
| 手元のブラウザから席の RDP | CSA の ZTNA。Resource Connector が中継し、SD-WAN のルータは通らない | SSE-02 |
