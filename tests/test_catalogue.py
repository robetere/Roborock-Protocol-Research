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

    def test_extended_a144(self):
        d=json.loads((ROOT/"catalogues/a144-extended-v0.2.json").read_text())
        e=d["enumerations"]
        self.assertEqual(len(e["FurnitureType"]["values"]),32)
        self.assertEqual(e["FurnitureType"]["values"]["FT_WARDROBE"],51)
        self.assertEqual(e["FurnitureType"]["values"]["FT_FAN"],73)
        self.assertEqual(d["map_records"]["25"]["stride"],23)
        self.assertEqual(d["map_records"]["15"]["fields"][4]["name"],"avoid_times")
        self.assertFalse(d["hardware_verified"])
        self.assertEqual(d["map_records"]["24"]["rendered_types"]["4"],"tile-pattern")
        self.assertEqual(e["DoorSillDataType"]["values"]["SlidingRail"],3)

    def test_visual_atlas_and_enum_audit(self):
        import xml.etree.ElementTree as ET
        d=json.loads((ROOT/"catalogues/a144-byte-layouts-v0.3.json").read_text())
        base=json.loads((ROOT/"catalogues/protocol-v0.1.json").read_text())
        self.assertEqual(set(d["blocks"]),set(base["shared"]["map_block_names"]))
        for code,block in d["blocks"].items():
            self.assertFalse(block["hardware_verified"])
            ET.parse(ROOT/"diagrams/a144"/("block-"+code+".svg"))
        self.assertEqual(d["blocks"]["51"]["fields"],[["X",2],["Y",2],["Sensor type",1],["Status",1]])
        self.assertEqual(sum(n for _,n in d["blocks"]["25"]["fields"]),23)
        e=json.loads((ROOT/"catalogues/a144-enums-v0.3.json").read_text())["tables"]
        self.assertEqual(len(e["NewFeatureStrBit"]["values"]),108)
        self.assertEqual(len(set(e["NewFeatureStrBit"]["values"].values())),107)
        self.assertEqual(e["RobotStateCode"]["values"]["SEARCH_FOR_DOCK"],7)
