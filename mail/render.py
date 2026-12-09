"""体験者への案内メール（HTML）をひな形から作る。

使い方:
  python3 mail/render.py --name 森 --start 2026-12-09 --end 2026-12-11 [--sender 山下] [--open]

- --end は portal-visitors invite の期限の日（`OK 招待した: ...（2026-12-11 まで）` に出る日）に合わせる
- --sender を省くと、差出人の名前は黄色の目印つきの <差出人の名前> のまま残る（貼り付けてから直す）
- 出力は mail/out/<name>.html（既定）。--open で Chrome に出す
"""

import argparse
import html
import subprocess
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEMPLATE = HERE / "invite-mail.template.html"
WEEKDAYS = "月火水木金土日"
PLACEHOLDER = '<span style="background: #fff3a3;">&lt;差出人の名前&gt;</span>'


def japanese_date(value: str) -> str:
    d = date.fromisoformat(value)
    return f"{d.isoformat()}（{WEEKDAYS[d.weekday()]}）"


def render(name: str, start: str, end: str, sender: str | None) -> str:
    sender_html = html.escape(sender) if sender else PLACEHOLDER
    return (
        TEMPLATE.read_text(encoding="utf-8")
        .replace("{{NAME}}", html.escape(name))
        .replace("{{START}}", japanese_date(start))
        .replace("{{END}}", japanese_date(end))
        .replace("{{SENDER}}", sender_html)
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--name", required=True, help="呼び名（「さん」は付けない。例: 森）")
    parser.add_argument("--start", required=True, help="利用開始日 YYYY-MM-DD")
    parser.add_argument("--end", required=True, help="利用の最終日 YYYY-MM-DD（招待の期限の日）")
    parser.add_argument("--sender", help="差出人の名前（省くと目印つきのまま）")
    parser.add_argument("--out", type=Path, help="出力先（既定: mail/out/<name>.html）")
    parser.add_argument("--open", action="store_true", help="Chrome で開く")
    args = parser.parse_args()

    out = args.out or HERE / "out" / f"{args.name}.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render(args.name, args.start, args.end, args.sender), encoding="utf-8")
    print(f"OK {out}")
    if args.open:
        subprocess.run(["open", "-a", "Google Chrome", str(out)], check=True)


if __name__ == "__main__":
    main()
