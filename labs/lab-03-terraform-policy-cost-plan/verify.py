#!/usr/bin/env python3
from __future__ import annotations

import json
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
manifest = json.loads((root / "lab-manifest.json").read_text(encoding="utf-8"))
missing = [name for name in manifest["required_files"] if not (root / name).exists() or (root / name).stat().st_size == 0]
report_file = root / "run-report.json"
status = "NOT_RUN"
if report_file.exists():
    status = json.loads(report_file.read_text(encoding="utf-8")).get("status", "UNKNOWN")
result = {"lab_id": manifest["lab_id"], "missing_files": missing, "runner_status": status, "verified": not missing and status == "PASS"}
(root / "verification.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result, indent=2))
sys.exit(0 if result["verified"] else 1)
