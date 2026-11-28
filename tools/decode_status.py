"""Independent, read-only decoding of selected static a144 consumer findings.
Synthetic inputs only in examples; no network or robot commands.
"""
import re

def capability_bit(value, index):
    """Return True/False for a present hex digit, None for absent/invalid data."""
    if type(index) is not int or index < 0:
        raise ValueError("index must be nonnegative integer")
    if not isinstance(value, str) or not re.fullmatch(r"[0-9a-fA-F]+", value):
        return None
    digit, bit = divmod(index, 4)
    if digit >= len(value):
        return None
    return bool(int(value[-1-digit],16) & (1 << bit))

FIELDS = {
    "dss": (("isAMReady_raw",0,2),("clearWaterBoxStatus",2,2),
            ("dirtyWaterBoxStatus",4,2),("dustBagStatus",6,2),
            ("waterBoxFilterStatus",8,2),("cleanFluidStatus",10,2),
            ("hatchDoorStatus",12,3),("dockCoolFanStatus",15,2),
            ("oilCleanFluidStatus",17,2)),
    "rss": (("robotRoller",2,1),("robotGuidingGutter",3,1),("robotSewageBox",4,1)),
    "wash_status": (("washingTaskStatus",0,8),("washingMode",8,24)),
    "common_status": (("changingMopStatus",16,3),),
}

def decode_field(name, value):
    """Return numeric subfields; do not infer normal/error meanings.
    Unsigned 32-bit input only; signed/oversized/unavailable data rejected.
    """
    if name not in FIELDS:
        raise ValueError("unknown namespace")
    if type(value) is not int or not 0 <= value <= 0xffffffff:
        raise ValueError("expected uint32")
    result={key:(value >> bit) & ((1 << width)-1) for key,bit,width in FIELDS[name]}
    if name=="dss":
        result["isAMReady_before_override"]=result["isAMReady_raw"]==2
    return result
