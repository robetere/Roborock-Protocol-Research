"""Independent offline extraction of the raw fields traced in a144 function 17543.

The source's model-dependent water conversion is deliberately not implemented.
Input is synthetic or user-provided uint32; no network access.
"""
def decode_packed_settings(value):
    if type(value) is not int or not 0 <= value <= 0xffffffff:
        raise ValueError("expected uint32")
    fmt=(value>>16)&1
    mop_type=(value>>17)&7
    mop_power=(value>>20)&7
    return {
        "format_selector":fmt,
        "fan_before_conversion":100+(value&15),
        "water_before_conversion":200+((value>>4)&(63 if fmt else 15)),
        "mop_route_before_conversion":300+((value>>(10 if fmt else 8))&15),
        "sequence_type":(value>>(14 if fmt else 12))&(3 if fmt else 15),
        "mop_type_raw":mop_type,
        "mop_power_raw":mop_power,
        "mop_type_display":mop_type or -1,
        "mop_power_display":mop_power or -1,
        "untraced_high_bits":value>>23,
    }
