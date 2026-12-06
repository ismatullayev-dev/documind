import json
from pathlib import Path

def save_report(report, output):
    Path(output).write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
