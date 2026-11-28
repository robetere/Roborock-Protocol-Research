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

    def test_consumer_decoders(self):
        import importlib.util
        from pathlib import Path
        root=Path(__file__).resolve().parents[1]
        spec=importlib.util.spec_from_file_location("decode_status",root/"tools/decode_status.py")
        m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
        for i in range(155):
            s=format(1<<i,"040x")
            self.assertIs(m.capability_bit(s,i),True)
            self.assertIs(m.capability_bit(s,(i+1)%155),False)
        self.assertIsNone(m.capability_bit("",0))
        self.assertIsNone(m.capability_bit("1",4))
        self.assertIsNone(m.capability_bit("zz",0))
        self.assertEqual(m.decode_field("wash_status",0x301),{"washingTaskStatus":1,"washingMode":3})
        self.assertEqual(m.decode_field("rss",0x14),{"robotRoller":1,"robotGuidingGutter":0,"robotSewageBox":1})
        self.assertEqual(m.decode_field("common_status",5<<16),{"changingMopStatus":5})
        d=m.decode_field("dss",2|(3<<4)|(5<<12)|(2<<17))
        self.assertTrue(d["isAMReady_before_override"])
        self.assertEqual(d["dirtyWaterBoxStatus"],3)
        self.assertEqual(d["hatchDoorStatus"],5)
        self.assertEqual(d["oilCleanFluidStatus"],2)
        with self.assertRaises(ValueError):m.decode_field("rss",True)
        import json
        c=json.loads((root/"catalogues/a144-consumers-v0.4.json").read_text())
        for record in c["packed_status"]:
            self.assertEqual([list(x) for x in m.FIELDS[record["name"]]],record["fields"])

    def test_rpc_dictionary(self):
        import json
        from pathlib import Path
        d=json.loads((Path(__file__).resolve().parents[1]/"catalogues/a144-rpc-v0.5.json").read_text())
        self.assertEqual(len(d["tables"]["default"]),102)
        self.assertEqual(len(d["tables"]["alternate"]),57)
        self.assertEqual(len(d["methods"]),388)
        self.assertEqual(sum(bool(m["direct_literal_refs"]) for m in d["methods"].values()),242)
        self.assertEqual(sum(len(m["direct_literal_refs"]) for m in d["methods"].values()),250)
        self.assertEqual(len(d["traces"]),27)
        self.assertEqual(d["traces"]["app_get_clean_estimate_info"]["parameter_shape"],"{}")
        self.assertEqual(d["traces"]["app_get_dryer_setting"]["parameter_shape"],"[]")
        self.assertFalse(any(m["hardware_verified"] for m in d["methods"].values()))
        self.assertEqual(d["tables"]["default"]["AppCharge"],"app_charge")
        self.assertEqual(d["tables"]["alternate"]["AppCharge"],"user.app_home")

    def test_read_consumer_ledger(self):
        import json
        import xml.etree.ElementTree as ET
        from pathlib import Path
        root=Path(__file__).resolve().parents[1]
        base=json.loads((root/"catalogues/a144-rpc-v0.5.json").read_text())
        d=json.loads((root/"catalogues/a144-read-consumers-v0.6.json").read_text())
        self.assertEqual(set(d["method_coverage"]),{k for k,v in base["methods"].items() if v["classification"]=="read_candidate"})
        self.assertEqual(len(d["method_coverage"]),134)
        self.assertEqual(len(d["wrappers"]),105)
        self.assertEqual(sum(bool(v["wrapper_functions"]) for v in d["method_coverage"].values()),118)
        self.assertEqual(len(d["traces"]),26)
        self.assertEqual(len(d["capability_gates"]),5)
        self.assertEqual(d["traces"]["get_debug_voxel_map"]["response_paths"],["result.status"])
        self.assertEqual(d["bitfields"]["map_beautification_status"]["bits"]["8"],"tofObsMapSwitch")
        self.assertFalse(any(v["hardware_verified"] for v in d["method_coverage"].values()))
        for name in ("map-beautification-status","offline-map-status","clean-timeline"):
            ET.parse(root/"diagrams/a144"/(name+".svg"))

    def test_timeline_map_catalogue(self):
        import json,importlib.util
        import xml.etree.ElementTree as ET
        from pathlib import Path
        root=Path(__file__).resolve().parents[1]
        d=json.loads((root/"catalogues/a144-timeline-map-v0.7.json").read_text())
        self.assertEqual(len(d["timeline"]["event_display_branches"]),19)
        self.assertFalse(d["hardware_verified"])
        spec=importlib.util.spec_from_file_location("timeline_settings",root/"tools/decode_timeline_settings.py")
        m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
        a=m.decode_packed_settings(3|(9<<4)|(5<<8)|(12<<12)|(2<<17)|(7<<20))
        self.assertEqual((a["format_selector"],a["fan_before_conversion"],a["water_before_conversion"],a["mop_route_before_conversion"],a["sequence_type"],a["mop_type_raw"],a["mop_power_raw"]),(0,103,209,305,12,2,7))
        b=m.decode_packed_settings(4|(45<<4)|(11<<10)|(3<<14)|(1<<16))
        self.assertEqual((b["format_selector"],b["fan_before_conversion"],b["water_before_conversion"],b["mop_route_before_conversion"],b["sequence_type"],b["mop_type_display"],b["mop_power_display"]),(1,104,245,311,3,-1,-1))
        with self.assertRaises(ValueError):m.decode_packed_settings(-1)
        for name in ("timeline-event","timeline-settings-0","timeline-settings-1","dynamic-map"):
            ET.parse(root/"diagrams/a144"/(name+".svg"))

    def test_static_followup_and_firmware_tool(self):
        import importlib.util,json
        import xml.etree.ElementTree as ET
        from pathlib import Path
        root=Path(__file__).resolve().parents[1]
        d=json.loads((root/"catalogues/a144-static-v0.8.json").read_text())
        self.assertEqual(len(d["particular_status"]["indices"]),69)
        self.assertEqual(d["particular_status"]["indices"]["44"],"RemainDryTime")
        self.assertEqual(d["particular_status"]["indices"]["64"],"Events")
        self.assertEqual(d["native"]["apk_native_so_count"],91)
        self.assertEqual(d["native"]["plugin_native_so_count"],0)
        self.assertFalse(d["hardware_verified"])
        spec=importlib.util.spec_from_file_location("get_firmware",root/"tools/get_firmware.py")
        m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
        self.assertEqual(m.candidate_urls({"firmwareUrl":"https://example.test/fw.bin","imageUrl":"https://example.test/image.png","downloadUrl":"http://example.test/fw.bin"}),["https://example.test/fw.bin"])
        self.assertFalse(m.https_url("https://user:secret@example.test/x"))
        self.assertFalse(m.https_url("file:///tmp/x"))
        self.assertFalse(m.safe_label("../a144"))
        self.assertEqual(m.metadata({"version":"02.52.86","updatable":False,"token":"secret"}),{"version":"02.52.86","updatable":False})
        for name in ("particular-status-order","estimate-units"):
            ET.parse(root/"diagrams/a144"/(name+".svg"))

    def test_bytecode_audit_header(self):
        import struct, json, importlib.util
        from pathlib import Path
        root=Path(__file__).resolve().parents[1]
        spec=importlib.util.spec_from_file_location("audit_hbc_headers",root/"tools/audit_hbc_headers.py")
        m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
        b=bytearray(200)
        struct.pack_into("<QI",b,0,0x1f1903c103bc1fc6,96)
        struct.pack_into("<I",b,32,len(b))
        struct.pack_into("<I",b,40,1)
        struct.pack_into("<4I",b,128,160,0,0x7a000000,0x20000000)
        struct.pack_into("<7I",b,160,192,1,1,0,160,0,0)
        d=m.audit(bytes(b),[""])
        self.assertEqual(d["validated_headers_or_boundaries"],1)
        self.assertEqual(d["overflow_headers"][0]["header_offset"],160)
        self.assertEqual(d["instructions"],1)
        with self.assertRaises(ValueError):m.audit(b"bad")
        c=json.loads((root/"catalogues/a144-bytecode-audit-v0.9.json").read_text())
        self.assertEqual(c["functions"],c["boundary_walk_complete"])
        self.assertEqual(c["resolved_prior_header_ids"],[647,2423,12623])

    def test_enum_inventory(self):
        import json, importlib.util
        import xml.etree.ElementTree as ET
        from pathlib import Path
        root=Path(__file__).resolve().parents[1]
        d=json.loads((root/"catalogues/a144-enum-inventory-v0.10.json").read_text())
        self.assertEqual(sum(v["total"] for v in d["scan"]["counts"].values()),2438)
        for v in d["scan"]["counts"].values():
            self.assertEqual(v["named"]+v["unnamed"],v["total"])
            self.assertEqual(v["layout_like"]+v["animation_like"]+v["review"],v["total"])
        self.assertEqual(len(d["scan"]["switch_sites"]),16)
        self.assertEqual(len(d["new_tables"]),17)
        self.assertEqual(d["new_tables"]["diffRes"]["values"]["getMap"],3)
        self.assertFalse(any(v["hardware_verified"] for v in d["new_tables"].values()))
        spec=importlib.util.spec_from_file_location("inventory",root/"tools/inventory_hbc_enums.py")
        m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
        self.assertEqual(len(m.FMTS),206)
        with self.assertRaises(ValueError):m.scan(b"bad")
        ET.parse(root/"diagrams/a144/map-result-enums.svg")

    def test_extended_enum_inventory(self):
        import json, importlib.util
        import xml.etree.ElementTree as ET
        from pathlib import Path
        root=Path(__file__).resolve().parents[1]
        d=json.loads((root/"catalogues/a144-enum-extended-v0.10.1.json").read_text())
        self.assertEqual(d["scan"]["integer_objects"]+d["scan"]["string_objects"]+d["scan"]["other_objects"],9820)
        self.assertEqual(sum(x["entries"] for x in d["switches"]),391)
        self.assertTrue(all(x["targets_and_default_on_instruction_boundary"] for x in d["switches"]))
        self.assertEqual(len(d["tables"]),10)
        self.assertEqual(d["tables"]["RobotState"]["values"]["CHANGING_MOP"],"CHANGING_MOP\t")
        spec=importlib.util.spec_from_file_location("extended_inventory",root/"tools/inventory_hbc_extended.py")
        m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
        self.assertEqual(len(m.FMTS),206)
        with self.assertRaises(ValueError):m.scan(b"bad")
        ET.parse(root/"diagrams/a144/enum-coverage.svg")

    def test_flow_and_grouping(self):
        import json,struct,sys
        from pathlib import Path
        import xml.etree.ElementTree as ET
        root=Path(__file__).resolve().parents[1]
        sys.path.insert(0,str(root/"tools"))
        try:
            from audit_hbc_flow import flow
            from group_enum_candidates import group,statistics
            b=bytearray(160)
            struct.pack_into("<QI",b,0,0x1f1903c103bc1fc6,96)
            struct.pack_into("<I",b,32,len(b))
            struct.pack_into("<I",b,40,1)
            struct.pack_into("<4I",b,128,144,4,0,0)
            b[144:148]=bytes([142,2,92,0])
            d=flow(bytes(b))
            self.assertEqual(d["counts"]["relative_branches"],1)
            self.assertEqual(d["problems"],[])
            b[145]=3
            self.assertTrue(flow(bytes(b))["problems"])
            row=dict(function=1,offset=2,kind="integer",name="A",assignment_offset=3,entries=2,bucket="review",fp="x")
            g=group([row,dict(row,function=2,name="B")],"fp")
            self.assertEqual(statistics(g)["additional_sites"],1)
            self.assertEqual(statistics(g)["groups_with_distinct_names"],1)
        finally:
            sys.path.pop(0)
        c=json.loads((root/"catalogues/a144-flow-groups-v0.10.2.json").read_text())
        self.assertEqual(c["flow"]["relative_branches"],84599)
        self.assertEqual(c["grouping"]["unordered"]["groups"]+c["grouping"]["unordered"]["additional_sites"],9820)
        self.assertEqual(sum(t["groups"] for t in c["grouping"]["by_kind"].values()),7010)
        self.assertEqual(len(c["tables"]),8)
        ET.parse(root/"diagrams/a144/enum-grouping.svg")

    def test_exception_audit(self):
        import json,struct,sys
        from pathlib import Path
        import xml.etree.ElementTree as ET
        root=Path(__file__).resolve().parents[1]
        sys.path.insert(0,str(root/"tools"))
        try:
            from audit_hbc_exceptions import audit,local_writes
            b=bytearray(180)
            struct.pack_into("<QI",b,0,0x1f1903c103bc1fc6,96)
            struct.pack_into("<I",b,32,len(b))
            struct.pack_into("<I",b,40,1)
            struct.pack_into("<4I",b,128,144,7,156,0x08000000)
            b[144:151]=bytes([95,0,93,1,92,1,136])
            struct.pack_into("<4I",b,156,1,0,2,2)
            d=audit(bytes(b))
            self.assertEqual(d["errors"],[])
            self.assertEqual(d["counts"]["valid_handler_records"],1)
            self.assertEqual(d["counts"]["catch_opcode_targets"],1)
            self.assertEqual(d["counts"]["exception_edge_recovered"],2)
            struct.pack_into("<I",b,168,3)
            self.assertTrue(audit(bytes(b))["errors"])
            ins={0:(3,(0,),2),2:(110,(1,5),5),5:(8,(2,1),8),8:(64,(0,2,1),13)}
            self.assertEqual(local_writes(ins,{0})[0]["constant_offset"],2)
            self.assertFalse(local_writes(ins,{0})[0]["adjacent"])
            self.assertEqual(local_writes(ins,{0,8}),[])
        finally:
            sys.path.pop(0)
        c=json.loads((root/"catalogues/a144-exceptions-v0.10.3.json").read_text())
        self.assertEqual(c["counts"]["handler_records"],2062)
        self.assertEqual(c["counts"]["normal_unreached"]-c["counts"]["exception_edge_recovered"],6938)
        self.assertEqual(len(c["multi_write_review"]),19)
        ET.parse(root/"diagrams/a144/hermes-exception-record.svg")
