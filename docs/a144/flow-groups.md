# Normal-flow and enumeration grouping audit — v0.10.2

[Catalogue](../../catalogues/a144-flow-groups-v0.10.2.json). The original product 146 plugin ZIP and extracted bundle hashes were rechecked against prior findings. No VM execution.

## Normal-flow audit

| Metric | Count |
|---|---:|
| functions | 34,803 |
| instructions | 1,238,750 |
| relative branches | 84,599 |
| closure refs | 34,802 |
| normal flow unreached instructions | 25,425 |
| basic block candidates | 174,556 |
| functions with normal flow gaps | 2,262 |
| generator resume sites | 1,773 |
| switch sites | 16 |
| switch entries | 391 |
| problems | 0 |

All decoded relative branch targets, switch entries/defaults, and explicit closure/function references examined by the audit were in bounds. Basic-block candidates are computed from entry points, branch targets and instructions following transfers. This is not an exception-aware CFG, proof of semantic correctness, or a complete call graph. Generator resume edges are simplified. The 25,425 instructions not reached by this approximation must not be called dead code; exception handlers and generator execution can explain gaps. The closure references are not observed runtime calls.

Reproduce offline with the same hashed bundle:

```sh
python tools/audit_hbc_flow.py /path/to/index.android.bundle --summary
```

## Candidate grouping

![Grouping comparison](../../diagrams/a144/enum-grouping.svg)

Exact decoded JSON content comparison gives 7,121 groups when preserving decoded key order, or 7,010 when sorting keys. The latter groups have 2,810 additional sites beyond their first representative. All 9,820 locations remain in the review inventory. 137 unordered groups have more than one nearby candidate name. They are not automatically aliases. Even ordered identical literals may be independently scoped.

| Kind | Unordered groups | Additional sites |
|---|---:|---:|
| Integer | 734 | 881 |
| String | 553 | 270 |
| Other | 5,723 | 1,659 |

Run `python tools/group_enum_candidates.py /path/to/index.android.bundle` for summary. Add `--sites` for a local metadata-only grouping ledger; do not publish unreviewed ledgers. Canonical fingerprints are calculated locally on request, not included in default inventory. Local grouping was measured from the decoded object inventory; the packaged grouping helper needs independent reproduction. This is review prioritisation, not completion or a reduction in mandatory source coverage.

## Selected additional literal definitions

### TaskListState

Function 9990, offset 542. task list UI state.

| Key | Value |
|---|---|
| `Normal` | `0` |
| `Editing` | `1` |
| `Adding` | `2` |
| `AddingTemplate` | `3` |

### CommandCardType

Function 9990, offset 562. scene card UI category.

| Key | Value |
|---|---|
| `Custom` | `0` |
| `Recommend` | `1` |
| `Add` | `2` |
| `Sort` | `3` |

### MapModelInCleanMode

Function 14143, offset 660. map interaction UI contexts, not robot states.

| Key | Value |
|---|---|
| `Global_Clean` | `Global_Clean` |
| `Segment_Clean_Edit` | `Segment_Clean_Edit` |
| `Zone_Clean_Edit` | `Zone_Clean_Edit` |
| `Segment_Clean_Read_Only` | `Segment_Clean_Read_Only` |
| `Zone_Clean_Read_Only` | `Zone_Clean_Read_Only` |
| `Global_Clean_With_Clean_Type` | `Global_Clean_With_Clean_Type` |
| `Segment_Clean_Edit_With_Timer` | `Segment_Clean_Edit_With_Timer` |
| `Segment_Clean_Edit_With_Clean_Type` | `Segment_Clean_Edit_With_Clean_Type` |
| `Segment_Clean_Read_Only_With_Clean_Type` | `Segment_Clean_Read_Only_With_Clean_Type` |
| `Segment_Clean_Sequential_Edit_With_Clean_Type` | `Segment_Clean_Sequential_Edit_With_Clean_Type` |
| `Segment_Clean_Sequential_Read_Only_With_Clean_Type` | `Segment_Clean_Sequential_Read_Only_With_Clean_Type` |
| `Segment_Clean_Sequential_Edit` | `Segment_Clean_Sequential_Edit` |
| `Segment_Clean_Sequential_Read_Only` | `Segment_Clean_Sequential_Read_Only` |
| `Clean_Type_Edit` | `Clean_Type_Edit` |
| `Segment_Edit` | `Segment_Edit` |
| `Wall_FBZ_Edit` | `Wall_FBZ_Edit` |
| `Goto_Edit` | `Goto_Edit` |
| `Reset_Map` | `Reset_Map` |
| `Carpet_Edit_Ignore` | `Carpet_Edit_Ignore` |
| `Patrol_Read_Only` | `Patrol_Read_Only` |
| `Patrol_Edit` | `Patrol_Edit` |

### RectPanType

Function 14940, offset 155. map rectangle interaction bit values; identical second literal is not proof of shared consumer. Additional identical literal at function 18210, offset 464.

| Key | Value |
|---|---|
| `PanTypeMove` | `1` |
| `PanTypeScale` | `2` |
| `PanTypeRotate` | `4` |
| `PanTypeMoveWall` | `8` |
| `PanTypeDragEnd` | `16` |
| `PanTypeDelete` | `32` |
| `PanTypeScaleLT` | `64` |
| `PanTypeScaleLB` | `128` |
| `PanTypeScaleRT` | `256` |
| `PanTypeSave` | `512` |

### DockShowSource

Function 17363, offset 491. dock display source.

| Key | Value |
|---|---|
| `Home` | `home` |
| `Map` | `map` |

### DecryptorType

Function 21296, offset 363. named compression/decoding choices; no confirmed payload or encryption binding.

| Key | Value |
|---|---|
| `gzip` | `gzip` |
| `Lz4` | `Lz4` |

### TimerTypes

Function 29971, offset 153. timer UI categories.

| Key | Value |
|---|---|
| `Smart` | `smart` |
| `Clean` | `clean` |
| `Patrol` | `patrol` |

### MatterStatus

Function 34058, offset 194. Matter application status labels, not proof of hardware support.

| Key | Value |
|---|---|
| `KeyNotExit` | `KeyNotExit` |
| `KeyCorrupt` | `KeyCorrupt` |
| `KeyDownloading` | `KeyDownloading` |
| `KeyDownloadSuccess` | `KeyDownloadSuccess` |
| `KeyDownloadFailure` | `KeyDownloadFailure` |
| `Preparing` | `Preparing` |
| `Ready` | `Ready` |
| `Joined` | `Joined` |
| `RPCError` | `RPCError` |

## Next

Exception tables and generator semantics, register definitions and uses across joins, conservative dynamic object construction, candidate-by-candidate disposition and module attribution. No automatic exclusion, inferred capability, or robot requests.
