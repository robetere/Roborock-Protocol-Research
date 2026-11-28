# Control Station interface findings — v0.11.0

Direct static inspection of the original APK 4.76.08, a144 product 146 plugin and its readable worker map parser. Hashes rechecked. [Catalogue](../../catalogues/a144-interface-v0.11.json), [offline helpers](../../tools/decode_interface.py), [synthetic tests](../../tests/test_interface.py). No robot requests or application execution.

## HUD and dock telemetry

| Raw field | Unit / meaning | Function and offset | Notes |
|---|---|---|---|
| `rdt` | s | 8423:5 | Copied to dryRemainTime; 8409 offsets 993–1090 divide by 60 or 3600. |
| `dry_status` | raw | 8392:182 | Equals 1 in a conditional branch; do not infer current drying from configuration or state alone. |
| `clean_area` | mm² | 8419:44 | fromSqmmToSqm (parser line 3962 divides by 1e6 and rounds). |
| `clean_percent` | percent | 8419:180 | Presence used for support; nonnegative positive value stored; app also resets for resume flag None. |
| `clean_time` | raw | 8419:66 | Parsed integer. Duration unit not proved by this function alone. |
| `extra_time` | raw | 8419:103 | Parsed integer; not established as remaining cleaning time. |
| `subdivision_sets` | raw | 8419:140 | Copied if present; exact semantics open. |
| `sub_zone` | raw | 8419:168 | Copied to subZone. |
| `last_clean_t` | Unix seconds (app interpretation) | 8419:306 | Date.getTime()/1000 minus last_clean_t, divided by 3600. |
| `replenish_mode` | raw | 8419:337 | Copied to supplementCleanStatus. |
| `wash_interval` | s | 15879:11 | Divides by 60 before parseInt; configuration not cycle countdown. |
| `smart_wash` | raw | 15879:44 | App performs model-dependent mode conversion. |
| `status` | raw | 15880:18 | Dryer setting converted to Boolean isStartDryerSwitchOn. |
| `on.dry_time` | raw | 15880:41 | Mode key looked up in air-dry or dryer configuration; not live rdt; units not inferred. |

A configured washing interval or dryer mode is not a physical servicing countdown. Show absent values as unknown; distinguish explicit zero from absent. No locally extrapolated wash-cycle time should be labelled robot reported. For dry countdown, show timestamp/freshness and only display as an active countdown if actual state confirms it. Static evidence establishes the app conversion, not the availability of fields on a particular unit.

## Batch settings and carpet flags

Function 6052 constructs the cmds array at offset 109 and consumes result entries keyed by selector. get_basic_switch_info and get_basic_carpet_info are additional **batch selectors**, not independently established standalone commands. Function 6052 offsets 192–232 feed the carpet decoder; offsets 292–371 feed the switch decoder including base16 string parsing. Functions 21288/21289, 21292/21293 cumulatively shift and mask based on field widths. No actual robot request used.

![Carpet configuration](../../diagrams/a144/carpet-config.svg)

| Bits | Field | Width |
|---|---|---:|
| 0 | `userModified` | 1 |
| 1–6 | `userSetIndex` | 6 |
| 7–14 | `carpetId` | 8 |
| 15 | `deepClean` | 1 |
| 16 | `addPdressure` | 1 |
| 17–19 | `priorityClean` | 3 |
| 20–22 | `cleanMode` | 3 |
| 23 | `longHaired` | 1 |
| 24 | `sidebrushlift` | 1 |
| 25 | `detectwire` | 1 |
| 26–28 | `shape` | 3 |
| 29–31 | `pileType` | 3 |

SwitchConfig fields: bit 0 autoTearDownMop, bits 1–10 reserved, bit 11 uncleanedAreaReminderStatus; bits 12+ unresolved. These are settings, not current actuator positions or detection events. Preserve unknown raw values and model-specific limits.

## Selective status

The three BigInt table entries at offset 8275184 are 0, 1 and 64. Function 8455 constructs mask 2^64−1, extracts 64-bit chunks, renders uppercase 16-digit hex with left padding, prepends each chunk and joins them. Empty selection renders sixteen zeros. Function 8456 sets an insertion-order index bit; table function 8379. This resolves the static chunk encoding left open in v0.8. Offline helper inspects supplied masks. Wire support and response key binding remain unverified.

## Dynamic map integrity

![Dynamic block envelope](../../diagrams/a144/dynamic-block-validation.svg)

Worker lines 1341–1345 base64 decode then validate; lines 3866–3886 sum contiguous header/payload lengths, reject combined zero and reject at five blocks. Lines 4097–4177 parse dynamic blocks with verification enabled. For selected count-based blocks the official parser returns an empty collection when a length mismatch is detected. A malformed furniture update must not be mistaken for a confirmed empty furniture layer.

| Block | Name | Record bytes | Parser line |
|---:|---|---:|---:|
| 25 | furnitures | 23 | 5214 |
| 27 | enemies | 6 | 5247 |
| 29 | stuckpts | 6 | 5273 |
| 30 | clffbz | 16 | 5288 |
| 31 | smartds | 16 | 5303 |
| 36 | extZones | 16 | 5353 |
| 34 | nonceData | 5 | 5336 |

Block 34 is count + records of type u8 and nonceData u32 LE. Strict record-count validation for 34 is a proposed safety guard; the worker does not explicitly perform that check. Offline helper rejects empty packets, malformed prefixes, count mismatches, oversize buffers and more than four blocks. These are stricter bounds than the official validator; not a claim about universal device formats. Unknown block metadata is retained.

**Proposed integration:** merge independently verified updates only into the matching map identity; retain absent layers, mark stale values, reject malformed updates atomically; do not clear valid cached furniture simply because a path update arrives without a furniture block. Even explicit valid zero counts need layer-specific replacement semantics verified. No Control Station code changes in this increment.

## APK bridge leads

The APK classes4.dex contains getMapData, getMapDataByPb, getMapDataByPbV2 and getMapDataPbWithStrategy strings and PluginSDKModule class-qualified inner class names. This suggests a target for protobuf/transport tracing; string presence alone cannot establish message schemas or whether a specific robot uses that route.

## Next high-value static targets

Missed cleaning reason and mop error/suberror enum consumers; path type and mop path association; relevant native bridge/map transport only. No further generic disassembly work unless needed. Stop when static evidence is exhausted and record concrete passive validation hypotheses.
