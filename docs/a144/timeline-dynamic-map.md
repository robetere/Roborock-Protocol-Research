# a144 timeline and dynamic map — v0.7.0

Static consumer analysis of the original product 146 plugin. Source ZIP and bundle hashes rechecked; offsets refer to the same Hermes v96 bundle as v0.6. [Machine-readable catalogue](../../catalogues/a144-timeline-map-v0.7.json). No live queries or proprietary source redistribution.

## Timeline event envelope

![Timeline event](../../diagrams/a144/timeline-event.svg)

Function 17502 builds live and historical request objects, reads result.events, result.more and result.from, and calls sorting and cleaning-event consumers. Function 17503 compares t and uses i in a tie case; timestamp units are not established. Function 17504 reads i/e. Function 17539 uses i for conditional display branches.

| ID | Display meaning (conditional) | Function 17539 branch offset | Resource/helper evidence |
|---:|---|---:|---|
| 11 | Conditional robot state transition; low battery, error, remote/tidy UI branches | 2695 | `clean_node_robot_error; clean_node_low_battery_to_back_charge` |
| 13 | Cleaning display branch; exact meaning unresolved | 2590 | `main_page_clean_3` |
| 21 | Cleaning setting/mode changes | 896 | `clean_node_manual_switch_cparam; clean_node_voice_switch_cparam` |
| 22 | Conditional quiet cleaning or pet deep cleaning | 2238 | `clean_node_silent_reduce_clean; clean_node_pet_deep_clean` |
| 45 | Mop raised for carpet | 818 | `clean_node_mop_up_clean_carpet` |
| 46 | Chassis raised for carpet | 740 | `clean_node_underpan_up_clean_carpet` |
| 52 | Mop washing family, conditional mode/temperature display | 4033 | `WashTowelModeMap` |
| 54 | Dust collection | 3896 | `dust_collection_title` |
| 55 | Mop installation | 3821 | `clean_node_setup_mop` |
| 56 | Mop removal | 3746 | `clean_node_unsetup_mop` |
| 57 | Mop changing | 3450 | `clean_node_mop_change_finish_desc` |
| 63 | Skip cleaning area | 2380 | `clean_node_skip_clean_area` |
| 64 | Object tidying, conditional on payload | 486 | `clean_node_tidyup_content` |
| 65 | Object movement, conditional on payload | 232 | `clean_node_move_content; status_move_object` |
| 31310 | Mop device description; meaning unresolved | 2546 | `getMopDevieceDesc` |
| 34210 | Mop device description; meaning unresolved | 2502 | `getMopDevieceDesc` |
| 342610 | Mop device description; meaning unresolved | 2458 | `getMopDevieceDesc` |
| 41312 | Switch to pure cleaning | 2419 | `clean_node_switch_to_pure_clean` |
| 44212 | Switch to pure cleaning | 2419 | `clean_node_switch_to_pure_clean` |

Event 47 is handled separately in 17504 with payload values 471–476; 25 is used in 17508 alongside 21. Do not infer wire meanings for these yet. Numeric e keys are event-specific; examples include 521–523 (52), 541 (54), 651–652 (65). This is not a complete payload schema. Preserve unrecognised events, original i/t/e and distinction from map block 51.

## Cleaning settings encodings

Function 17542 uses keyed entries 3, 4, 5, 6, 9, 11 for fan, water, mop route, cleaning count, mop type and power. Offsets 33,63,136 show base additions 100,200,300 respectively; water passes through convertWaterMode.

Function 17543 extracts a second packed representation. Bit 16 changes widths and shifts of water, route and sequence fields. Both share fan at bits 0–3, mop type 17–19 and power 20–22. Zero mop type or power is displayed as -1. Model-dependent water conversion is not recovered.

![Format 0](../../diagrams/a144/timeline-settings-0.svg)

![Format 1](../../diagrams/a144/timeline-settings-1.svg)

The independent offline decoder [decode_timeline_settings.py](../../tools/decode_timeline_settings.py) reports the intermediate raw-plus-base values and retains untraced high bits. Synthetic tests cover both formats; no live requests.

## Dynamic map

![Dynamic map flow](../../diagrams/a144/dynamic-map.svg)

Function 10383 supplies cached nonce and a Date.getTime-derived round value; passes the outer response result to 10386. That consumer checks nested result values 0,1,2, nonce, diff, robot_data, and conditionally requests a full map. Exact discriminator meanings and difference item schema not fully established.

Function 10396 passes caller parameters to dynamic data wrapper; reads result.nonce and result.data_id. Function 10399 parses result.data with parseDynamic, then processes floorMap, obstacles, dirt and patrol structures, updating per-ID state. Function 10394 has a special branch for ID 3 updating robot, mopPath, path and optional pathArg. This supports investigating incremental updates, but does not establish universal payload format or full-map replacement rules. Retain stale/source flags and independently verify a baseline before merging live data.

## Particular status

Function 8458 calls getHexState before getParticulaStatus, selects named fields including State, Battery, CleanTime, ErrorCode, DockError, RobotCommonStatus, CleanTidyStatus, Events and InMotionState. Functions 8455/8456 construct a BigInt from indices of keys in an ordered states Map and format hexadecimal chunks. Exact full ordering and chunk width remain unverified. Selection order is not the bit index. No live request or activation attempted.

## Contribution

Use the finding issue template and cite exact source hashes, function ID and instruction offsets. Keep static display meanings separate from wire meanings, and submit synthetic inputs only. Outstanding: complete event branch and payload extraction, time units, map diff object schema, full particular-status selector ordering, dock component values, cleaning estimate scaling.
