"""Wi-Fi roast entry: pull the line, gauge it against the cap, sign off."""

import json
import os
from pathlib import Path

ROAST_CAP = 180
SUBJECT = "wifi-no-mercy"


def pull():
    src = Path(__file__).resolve().parent / "entry.txt"
    return src.read_text(encoding="utf-8").strip()


def gauge(line):
    checks = [
        ("length", len(line) <= ROAST_CAP),
        ("nonempty", bool(line.strip())),
        ("single", "\n" not in line),
    ]
    return {name: ok for name, ok in checks}


def sign_off(line, checks):
    payload = {
        "subject": SUBJECT,
        "checks": checks,
        "burn_chars": len(line),
        "greenlit": all(checks.values()),
    }
    return payload


def stage(line):
    pen = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    pen.mkdir(parents=True, exist_ok=True)
    (pen / "entry.txt").write_text(line + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    line = pull()
    checks = gauge(line)
    payload = sign_off(line, checks)
    stage(line)
    payload["preview"] = line[:40]
    print(json.dumps(payload))
