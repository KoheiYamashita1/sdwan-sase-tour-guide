# SSE-01 CORP の通信を SD-WAN から CSA へ自動トンネルで送る（SIA）

- 時間: 15 分 / 前提: BASE-06 と FEAT-01（FEAT-01 のツアーはまだ無い） / 使う画面: SD-WAN Manager、ポータルの説明（CSA の画面のサンプル）
- 区分: 必須

## 目的

Secure Internet Access（SIA）は、拠点のインターネット向けの通信を、拠点から直接ではなく Cisco Secure Access（CSA）を通して出す形です。
SD-WAN Manager の Policy Group だけで、site-172 のルータ（C8KV-172）から CSA に IPsec のトンネルが自動で張られる様子を見ます。
Policy Group の中身と、通信を CSA に向ける Policy の読み方は、前提の BASE-06 で見ています。

## 流れ

| 手順 | やること | 確認すること | 確認 |
|---|---|---|---|
| 1 トンネルとトラッカー | **Monitor** > **Devices** で、**Hostname** の列の `C8KV-172` をクリックし、上のタブの **Interfaces** で Tunnel16000001 と Tunnel16000002 を探す。右上の **View old version** で従来の表示にし、左のメニューの **Real Time** の **Device options** で **Endpoint Tracker Info** を選び、`DefaultTracker` を見る（Real Time は従来の表示にだけある） | トンネル 2 本とも up、トラッカーも up | クイズ（ふだん通信を運ぶトンネル） |
| 2 CSA のトンネルグループ | 説明を読む（CSA の画面のサンプル。いまは C8KV-172 と、SSE-09 で使う C8KV-173 の 2 つが並ぶ） | — | 自己申告 |
| 3 端末から見た出口 | 説明を読む（端末 VM の送信元の IP） | — | クイズ（トンネルが 2 本とも落ちたとき） |
| 4 CSA のアクティビティ（任意） | 説明を読む（CSA の Activity Search のサンプル） | — | 自己申告 |

## 補足

- 手順 4 は任意です。飛ばしてもツアーはクリアになります。CSA のログは SSE-03（任意）で詳しく見ます
- BASE-04 の手順 5（インターネット向けの通信が data policy で SSE TUNNEL に向く）と同じ仕組みです
