"""Independent offline a144 interface helpers. No network or robot commands."""
import base64, binascii, math, re, struct
CARPET_FIELDS=(("userModified",0,1),("userSetIndex",1,6),("carpetId",7,8),("deepClean",15,1),("addPdressure",16,1),("priorityClean",17,3),("cleanMode",20,3),("longHaired",23,1),("sidebrushlift",24,1),("detectwire",25,1),("shape",26,3),("pileType",29,3))
SWITCH_FIELDS=(("autoTearDownMop",0,1),("reserved",1,10),("uncleanedAreaReminderStatus",11,1))
FIXED_DYNAMIC={25:23,27:6,29:6,30:16,31:16,36:16,34:5}
MAX_PACKET=16*1024*1024

def uint32(value):
    if type(value) is not int or not 0<=value<=0xffffffff:
        raise ValueError("expected uint32")
    return value

def decode_carpet(value):
    v=uint32(value)
    return {n:(v>>s)&((1<<w)-1) for n,s,w in CARPET_FIELDS}

def decode_switch(value):
    if isinstance(value,str):
        if not re.fullmatch(r"(?:0[xX])?[0-9a-fA-F]{1,8}",value):
            raise ValueError("expected hex uint32")
        value=int(value,16)
    v=uint32(value)
    result={n:(v>>s)&((1<<w)-1) for n,s,w in SWITCH_FIELDS}
    result["untraced_high_bits"]=v>>12
    return result

def normalise_status(status):
    """Preserve explicit zero, missing or invalid fields remain None.
    Units are only assigned when evidenced; raw values are retained separately by callers.
    """
    if not isinstance(status,dict):
        raise ValueError("expected status object")
    def numeric(key):
        v=status.get(key)
        if type(v) is int and 0<=v<=2**53-1:return v
        if type(v) is float and math.isfinite(v) and 0<=v<=2**53-1:return v
        return None
    area=numeric("clean_area");progress=numeric("clean_percent");interval=numeric("wash_interval")
    return {"dry_remaining_s":numeric("rdt"),
            "cleaned_area_m2":None if area is None else area/1000000,
            "clean_progress_percent":progress if progress is not None and progress<=100 else None,
            "wash_interval_s":interval,
            "wash_interval_minutes":None if interval is None else interval/60,
            "last_clean_unix_s":numeric("last_clean_t")}

def decode_selector(mask, indices):
    """Inspect a supplied mask offline; indices is the ordered static catalogue mapping."""
    if not isinstance(mask,str) or not re.fullmatch(r"[0-9a-fA-F]{16}(?:[0-9a-fA-F]{16})?",mask):
        raise ValueError("expected one or two 16-digit chunks")
    n=int(mask,16)
    return {"selected":[indices[str(i)] for i in range(69) if n&(1<<i)],
            "untraced_high_bits":n>>69}

def inspect_dynamic_blocks(encoded):
    """Conservative, metadata-only validator for nonempty dynamic packets.
    Rejects entire malformed packet; never applies a cache update or treats invalid data as empty.
    Unknown block IDs retained as metadata; valid structure does not mean valid semantics.
    """
    if not isinstance(encoded,(str,bytes)) or len(encoded)>((MAX_PACKET+2)//3)*4:
        raise ValueError("invalid or oversized base64")
    try:data=base64.b64decode(encoded,validate=True)
    except (ValueError,binascii.Error) as e:raise ValueError("invalid base64") from e
    if not data or len(data)>MAX_PACKET:raise ValueError("empty or oversized dynamic packet")
    pos=0;rows=[]
    while pos<len(data):
        if len(rows)>=4 or len(data)-pos<8:
            raise ValueError("dynamic block limit or truncated prefix")
        typ,header,payload=struct.unpack_from("<HHI",data,pos)
        if header<8 or header+payload>len(data)-pos:
            raise ValueError("invalid block bounds")
        row={"type":typ,"header_bytes":header,"payload_bytes":payload}
        if typ in FIXED_DYNAMIC:
            if header<12:raise ValueError("missing record count")
            count=struct.unpack_from("<I",data,pos+8)[0]
            if count*FIXED_DYNAMIC[typ]!=payload:raise ValueError("record length mismatch")
            row["count"]=count
        rows.append(row);pos+=header+payload
    return rows
