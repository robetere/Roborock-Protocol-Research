# Extended enum inventory — v0.10.1

[Catalogue](../../catalogues/a144-enum-extended-v0.10.1.json) · [Offline scanner](../../tools/inventory_hbc_extended.py)

Source ZIP and HBC hashes match earlier catalogues. This pass extends the local scan to other value types, arrays, adjacent property writes and immediate-switch targets. No execution. Counts are candidate sites, not unique enums; do not sum the overlapping categories as protocol coverage.

| Candidate | Count |
|---|---:|
| Integer objects | 1,615 |
| String objects | 823 |
| Other objects (mixed or other homogeneous types) | 7,382 |
| Total buffered objects | 9,820 |
| Buffered arrays | 2,934 |
| Adjacent literal/property-write pairs | 18,139 |
| Immediate switch tables | 16 |
| Switch table entries | 391 |

![Object candidate distribution](../../diagrams/a144/enum-coverage.svg)

No literal decode errors in selected bounded object/array scan. Adjacent writes do not prove dynamic enumeration construction. For switch tables, table address is the aligned absolute instruction address plus relative table offset; targets and default relative to switch instruction. Cross-checked against the pinned hermes-dec parser. All 391 entries and 16 default targets land on decoded instruction boundaries. This verifies layout, not meaning.

| Function | Offset | Case range | Distinct table targets |
|---:|---:|---|---:|
| 691 | 13 | 0–25 | 20 |
| 866 | 34 | 0–25 | 12 |
| 879 | 24 | 0–22 | 7 |
| 881 | 159 | 0–25 | 6 |
| 989 | 155 | 0–22 | 20 |
| 2472 | 13 | 0–25 | 20 |
| 2645 | 34 | 0–25 | 12 |
| 2662 | 38 | 0–22 | 9 |
| 2664 | 157 | 0–25 | 5 |
| 2771 | 155 | 0–22 | 20 |
| 12627 | 13 | 0–25 | 20 |
| 12782 | 35 | 0–25 | 12 |
| 12821 | 24 | 0–23 | 5 |
| 12821 | 273 | 0–19 | 7 |
| 12827 | 116 | 0–23 | 7 |
| 12927 | 209 | 0–22 | 20 |

## Selected application definitions

### RobotState

Function 8379, offset 504. Display string namespace. The trailing tab in CHANGING_MOP is in the literal; preserve raw value..

| Identifier | Literal |
|---|---|
| `UNKNOWN` | `"UNKNOWN"` |
| `INITIAL` | `"INITIAL"` |
| `SLEEPING` | `"SLEEPING"` |
| `WAITING` | `"WAITING"` |
| `REMOTE` | `"REMOTE"` |
| `CLEAN` | `"CLEAN"` |
| `BACK_TO_DOCK` | `"BACK_TO_DOCK"` |
| `CHARGING` | `"CHARGING"` |
| `CHARGE_ERROR` | `"CHARGE_ERROR"` |
| `FULL_CHARGE` | `"FULL_CHARGE"` |
| `PAUSE` | `"PAUSE"` |
| `SPOT_CLEAN` | `"SPOT_CLEAN"` |
| `MALFUNCTIONING` | `"MALFUNCTIONING"` |
| `PREPARE_SHUTDOWN` | `"PREPARE_SHUTDOWN"` |
| `UPDATING` | `"UPDATING"` |
| `RUB_TO_DOCK` | `"RUB_TO_DOCK"` |
| `GOTO_TARGET` | `"GOTO_TARGET"` |
| `ZONED_CLEAN` | `"ZONED_CLEAN"` |
| `SEGMENT_CLEAN` | `"SEGMENT_CLEAN"` |
| `OFF_LINE` | `"OFF_LINE"` |
| `COLLECTING_DUST` | `"COLLECTING_DUST"` |
| `WASHING_DUSTER` | `"WASHING_DUSTER"` |
| `MOPPING` | `"MOPPING"` |
| `CLEAN_MOP_CLEANING` | `"CLEAN_MOP_CLEANING"` |
| `CLEAN_MOP_MOPPING` | `"CLEAN_MOP_MOPPING"` |
| `SEGMENT_MOPPING` | `"SEGMENT_MOPPING"` |
| `SEGMENT_CLEAN_MOP_CLEANING` | `"SEGMENT_CLEAN_MOP_CLEANING"` |
| `SEGMENT_CLEAN_MOP_MOPPING` | `"SEGMENT_CLEAN_MOP_MOPPING"` |
| `ZONED_MOPPING` | `"ZONED_MOPPING"` |
| `ZONED_CLEAN_MOP_CLEANING` | `"ZONED_CLEAN_MOP_CLEANING"` |
| `ZONED_CLEAN_MOP_MOPPING` | `"ZONED_CLEAN_MOP_MOPPING"` |
| `BACK_TO_DOCK_WASHING_DUSTER` | `"BACK_TO_DOCK_WASHING_DUSTER"` |
| `AIR_DRYING_STOPPING` | `"AIR_DRYING_STOPPING"` |
| `VOICE_CHATTING` | `"VOICE_CHATTING"` |
| `QUICK_BUILDING_MAP` | `"QUICK_BUILDING_MAP"` |
| `EGG_ATTACK` | `"EGG_ATTACK"` |
| `PATROL` | `"PATROL"` |
| `SETUP_MOP` | `"SETUP_MOP"` |
| `TEARDOWN_MOP` | `"TEARDOWN_MOP"` |
| `EXHIBITIONMODE` | `"EXHIBITIONMODE"` |
| `DANCE` | `"DANCE"` |
| `TIDY_UP_HOUSEWORK` | `"TIDY_UP_HOUSEWORK"` |
| `REMOTE_PICKUP` | `"REMOTE_PICKUP"` |
| `EMERGENCY_STOP` | `"EMERGENCY_STOP"` |
| `ARM_RESETTING` | `"ARM_RESETTING"` |
| `PROGRAM_MODE` | `"PROGRAM_MODE"` |
| `CHANGING_MOP` | `"CHANGING_MOP\t"` |

### RobotCompactState

Function 8379, offset 528. Compact display state labels, not raw numeric robot values.

| Identifier | Literal |
|---|---|
| `UNKNOWN` | `"UNKNOWN"` |
| `INITIAL` | `"INITIAL"` |
| `SLEEPING` | `"SLEEPING"` |
| `WAITING` | `"WAITING"` |
| `REMOTE` | `"REMOTE"` |
| `CLEAN` | `"CLEAN"` |
| `BACK_TO_DOCK` | `"BACK_TO_DOCK"` |
| `CHARGING` | `"CHARGING"` |
| `CHARGE_ERROR` | `"CHARGE_ERROR"` |
| `FULL_CHARGE` | `"FULL_CHARGE"` |
| `PAUSE` | `"PAUSE"` |
| `SPOT_CLEAN` | `"SPOT_CLEAN"` |
| `MALFUNCTIONING` | `"MALFUNCTIONING"` |
| `PREPARE_SHUTDOWN` | `"PREPARE_SHUTDOWN"` |
| `UPDATING` | `"UPDATING"` |
| `RUB_TO_DOCK` | `"RUB_TO_DOCK"` |
| `GOTO_TARGET` | `"GOTO_TARGET"` |
| `ZONED_CLEAN` | `"ZONED_CLEAN"` |
| `SEGMENT_CLEAN` | `"SEGMENT_CLEAN"` |
| `OFF_LINE` | `"OFF_LINE"` |

### AIInfoPageType

Function 10677, offset 12168. Map information page names; distinct from block IDs.

| Identifier | Literal |
|---|---|
| `None` | `"None"` |
| `Carpet` | `"Carpet"` |
| `Object` | `"Object"` |
| `DoorSill` | `"DoorSill"` |
| `StuckZone` | `"StuckZone"` |
| `CliffZone` | `"CliffZone"` |
| `DirtyZone` | `"DirtyZone"` |
| `RoomTag` | `"RoomTag"` |
| `Patrol` | `"Patrol"` |
| `Furniture` | `"Furniture"` |
| `FbzWall` | `"FbzWall"` |
| `LowSpace` | `"LowSpace"` |
| `TidyUpZone` | `"TidyUpZone"` |
| `Curtain` | `"Curtain"` |

### SmartSceneMode

Function 10030, offset 677. Scene UI categories.

| Identifier | Literal |
|---|---|
| `GlobalClean` | `"GlobalClean"` |
| `Segment` | `"Segment"` |
| `Zone` | `"Zone"` |

### MapSaveActionSheetMode

Function 14869, offset 389. Map save dialogue modes, not RPC return codes.

| Identifier | Literal |
|---|---|
| `Default` | `0` |
| `SaveNewMapInSingleFloor` | `1` |
| `SingleFloorWithoutSave` | `2` |
| `KeepMap` | `3` |

### FBPageType

Function 20127, offset 428. Object/dirt feedback page types.

| Identifier | Literal |
|---|---|
| `FB_Object` | `1` |
| `FB_Dirty` | `2` |

### ObjSelectPageType

Function 20220, offset 572. Object selection page types.

| Identifier | Literal |
|---|---|
| `Role` | `1` |
| `Type` | `2` |
| `Result` | `3` |
| `DirtyType` | `4` |

### ShowMapType

Function 22263, offset 1147. Map display types.

| Identifier | Literal |
|---|---|
| `NORMAL` | `"2d"` |
| `AR` | `"ar"` |
| `THREE` | `"3d"` |

### ARScanStatus

Function 27549, offset 656. AR scanning UI labels.

| Identifier | Literal |
|---|---|
| `INIT` | `"init"` |
| `SCANNING` | `"scanning"` |
| `PAUSED` | `"paused"` |

### aiRobotType

Function 20909, offset 622. Application assistant/message categories; no raw hardware error meanings.

| Identifier | Literal |
|---|---|
| `Toast` | `1` |
| `Error` | `2` |
| `Reminder` | `3` |
| `StateTip` | `4` |
| `CleanRecord` | `5` |
| `Supplies` | `6` |
| `Soundpkg` | `7` |
| `Furniture` | `8` |
| `SmartFbzs` | `9` |
| `MapStatus` | `10` |
| `Sensor` | `11` |
| `AnnualReport` | `0` |
| `NetStatus` | `13` |
| `LangMismatch` | `14` |
| `MapSetupGuide` | `15` |

The raw CHANGING_MOP string includes a trailing tab. It is not a new numeric state. Preserve source spelling and separate display strings from the wire namespace.

## Reproduce

```sh
python tools/inventory_hbc_extended.py /path/to/index.android.bundle > enum-extended.local.json
```

The scanner writes metadata only, not raw values. Keep local output private until reviewed. Each candidate is identified by source hash, function and instruction offset. For any review disposition, document the relevant consumers or reason for exclusion. The historical 0.10 scanner is preserved. The new scanner has the same 2–200 literal entry limit; mixed/array scan and switch counts are not exhaustive coverage of all possible enum constructions.

## Remaining

Full candidate disposition and deduplication; conditional comparison chains and non-adjacent writes; dynamic object construction and data-flow; full independent disassembler run; semantic switch review. Do not close the static milestone on structural coverage alone.
