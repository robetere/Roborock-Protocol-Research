import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
from sensor_timing_lab import analyze
class SensorTimingLabTests(unittest.TestCase):
    def capture(self):
        return {"method":"get_rt_clean_detail","received_at_ms":1800000030000,"session_start_ms":1800000000000,"result":{"events":[{"i":123,"t":5,"e":{"1":4,"private":"not for report"}},{"i":456,"t":15,"e":{}},{"i":789,"t":15,"e":{}}]},"anchors":[{"index":0,"utc_ms":1800000005000,"uncertainty_ms":100},{"index":1,"utc_ms":1800000015000,"uncertainty_ms":100}]}
    def test_relative_hypothesis_not_proof(self):
        report=analyze(self.capture())
        h={v["interpretation"]:v for v in report["hypotheses"]}
        self.assertTrue(h["session_elapsed_seconds"]["anchors_compatible"])
        self.assertFalse(h["session_elapsed_milliseconds"]["anchors_compatible"])
        self.assertFalse(report["occurrence_time_verified"])
        self.assertFalse(report["bumper_identity_verified"])
        self.assertEqual(report["ordering"]["adjacent_ties"],1)
        self.assertNotIn("private",str(report))
    def test_without_anchors_never_confirms(self):
        c=self.capture()
        c.pop("anchors")
        self.assertTrue(all(not h["anchors_compatible"] for h in analyze(c)["hypotheses"]))
    def test_bad_values_and_unknown_method(self):
        for value in (True,-1,"5",1.25):
            c=self.capture()
            c["result"]["events"][0]["t"]=value
            with self.assertRaises(ValueError):analyze(c)
        c=self.capture()
        c["method"]="app_start"
        with self.assertRaises(ValueError):analyze(c)
    def test_duplicate_anchors(self):
        c=self.capture()
        c["anchors"].append(c["anchors"][0])
        with self.assertRaises(ValueError):analyze(c)
