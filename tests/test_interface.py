import base64,importlib.util,json,struct,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("interface",ROOT/"tools/decode_interface.py")
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class InterfaceTests(unittest.TestCase):
    def test_carpet(self):
        v=(1|(34<<1)|(206<<7)|(1<<15)|(1<<16)|(5<<17)|(3<<20)|(1<<23)|(1<<24)|(1<<25)|(1<<26)|(4<<29))
        d=m.decode_carpet(v)
        self.assertEqual((d["carpetId"],d["userSetIndex"],d["priorityClean"],d["pileType"]),(206,34,5,4))
        self.assertEqual(d["sidebrushlift"],1)
        self.assertEqual(sum(w for _,_,w in m.CARPET_FIELDS),32)
    def test_switch(self):
        d=m.decode_switch("0x1801")
        self.assertEqual(d,{"autoTearDownMop":1,"reserved":0,"uncleanedAreaReminderStatus":1,"untraced_high_bits":1})
        for v in (-1,True,"abcx","FFFFFFFFF"):
            with self.assertRaises(ValueError):m.decode_switch(v)
    def test_status(self):
        self.assertEqual(m.normalise_status({"rdt":0})["dry_remaining_s"],0)
        self.assertIsNone(m.normalise_status({})["dry_remaining_s"])
        d=m.normalise_status({"clean_area":1250000,"clean_percent":102,"wash_interval":900,"rdt":3600})
        self.assertEqual(d["cleaned_area_m2"],1.25)
        self.assertEqual(d["wash_interval_minutes"],15)
        self.assertIsNone(d["clean_progress_percent"])
        self.assertIsNone(m.normalise_status({"rdt":True})["dry_remaining_s"])
    def test_selector(self):
        cat=json.loads((ROOT/"catalogues/a144-interface-v0.11.json").read_text())
        indices=cat["selector"]["indices"]
        self.assertEqual(len(indices),69)
        self.assertEqual(m.decode_selector(f"{(1<<64)|(1<<44):032X}",indices)["selected"],["RemainDryTime","Events"])
        self.assertEqual(m.decode_selector("0000000000000000",indices)["selected"],[])
    def test_dynamic(self):
        def block(t,n,p):return struct.pack("<HHII",t,12,len(p),n)+p
        e=lambda b:base64.b64encode(b)
        self.assertEqual(m.inspect_dynamic_blocks(e(block(25,1,b"\0"*23)+block(34,1,b"\0"*5)))[0]["count"],1)
        self.assertEqual(m.inspect_dynamic_blocks(e(block(25,0,b"")))[0]["count"],0)
        for bad in (block(25,1,b""),block(34,1,b"\0"*4),b"",struct.pack("<HHI",25,7,0),block(25,0,b"")*5):
            with self.assertRaises(ValueError):m.inspect_dynamic_blocks(e(bad))
        with self.assertRaises(ValueError):m.inspect_dynamic_blocks("###")
    def test_catalogue_consistency(self):
        d=json.loads((ROOT/"catalogues/a144-interface-v0.11.json").read_text())
        self.assertEqual(d["packed"]["carpet"]["fields"],[list(x) for x in m.CARPET_FIELDS])
        self.assertFalse(d["hardware_verified"])
        import xml.etree.ElementTree as ET
        for n in ("carpet-config","dynamic-block-validation"):
            ET.parse(ROOT/"diagrams/a144"/(n+".svg"))
