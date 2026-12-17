# AI-assisted educational portfolio demo; independently review before operational use.
"""Synthetic telemetry ingestion and correlation lab. No live hosts or Splunk.
Run: python demo.py [--self-test]
Demonstrates normalization of Windows, Sysmon and firewall sample records.
"""
import argparse
from datetime import datetime
import json
import unittest

SCHEMA = {"windows": ("host", "EventCode"), "sysmon": ("host", "Image"),
          "pfsense": ("src", "dst", "action")}
def normalize(record):
    source = record["source"]
    if source not in SCHEMA:
        raise ValueError("unknown source")
    missing = [field for field in SCHEMA[source] if field not in record]
    if missing:
        raise ValueError("missing fields: " + ", ".join(missing))
    t = datetime.fromisoformat(record["time"].replace("Z", "+00:00"))
    if t.tzinfo is None:
        raise ValueError("timezone required")
    return {"source":source, "time":t.isoformat(),
            "entity":record.get("host", record.get("src")), "details":
            {k:v for k,v in record.items() if k not in ("source", "time")}}

def pipeline(records):
    accepted, rejected = [], []
    for record in records:
        try:
            accepted.append(normalize(record))
        except (KeyError, ValueError, TypeError) as exc:
            rejected.append({"source":record.get("source","unknown"), "reason":str(exc)})
    accepted.sort(key=lambda a:datetime.fromisoformat(a["time"]))
    counts = {}
    for event in accepted:
        counts[event["source"]] = counts.get(event["source"], 0) + 1
    return {"accepted":accepted,"source_counts":counts,"rejected":rejected}

def fixture():
    return [
        {"source":"pfsense","time":"2026-01-01T10:03:00Z","src":"192.0.2.10",
         "dst":"198.51.100.10","action":"block"},
        {"source":"windows","time":"2026-01-01T10:01:00Z","host":"LAB-DC","EventCode":4625},
        {"source":"sysmon","time":"2026-01-01T10:02:00Z","host":"LAB-WS","Image":"cmd.exe"},
        {"source":"windows","time":"2026-01-01T10:04:00Z","host":"LAB-DC"}]

class Tests(unittest.TestCase):
    def test_pipeline(self):
        r = pipeline(fixture())
        self.assertEqual(r["source_counts"], {"windows":1,"sysmon":1,"pfsense":1})
        self.assertEqual(len(r["rejected"]),1)
        self.assertEqual(r["accepted"][0]["source"],"windows")
    def test_unknown(self):
        self.assertEqual(len(pipeline([{"source":"unknown"}])["rejected"]),1)
    def test_empty(self):
        self.assertEqual(pipeline([])["source_counts"],{})
    def test_timezone_required(self):
        with self.assertRaises(ValueError):
            normalize({"source":"windows","time":"2026-01-01","host":"x","EventCode":1})

if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--self-test",action="store_true")
    if p.parse_args().self_test:
        unittest.main(argv=["demo"],verbosity=2)
    else:
        print(json.dumps({"dataset":"synthetic", **pipeline(fixture())},indent=2))
