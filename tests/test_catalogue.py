import json,unittest,importlib.util
from pathlib import Path
from types import SimpleNamespace as NS
ROOT=Path(__file__).resolve().parents[1]
class Tests(unittest.TestCase):
    def test_catalogue(self):
        d=json.loads((ROOT/"catalogues/protocol-v0.1.json").read_text())
        self.assertEqual(len(d["shared"]["map_block_names"]),59)
        self.assertEqual(len(d["obstacle_entries"]),25)
        self.assertEqual(len(d["shared"]["home_card_state_display_mapping"]),36)
        self.assertEqual(sum(len(v["status"]) for v in d["a144"]["sensor_info"]["types"].values()),17)
        self.assertEqual(d["shared"]["map_block_names"]["51"],"sensorInfo")
        self.assertEqual(d["obstacle_entries"]["51"]["english_gloss"],"Curled fabric")
    def test_model_selection(self):
        spec=importlib.util.spec_from_file_location("downloader",ROOT/"tools/download_plugin.py")
        m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
        rows=m.product_rows(NS(category_detail_list=[NS(product_list=[NS(model="roborock.vacuum.a144",id=146),NS(model="roborock.vacuum.a15",id=20),NS(model="../bad",id=1)])]))
        self.assertEqual(m.matching(rows,"a144"),[("roborock.vacuum.a144",146)])
        self.assertEqual(m.matching(rows,"roborock.vacuum.a15",20),[("roborock.vacuum.a15",20)])
        self.assertEqual(m.matching(rows,"a1"),[])
        self.assertEqual(len(rows),2)
