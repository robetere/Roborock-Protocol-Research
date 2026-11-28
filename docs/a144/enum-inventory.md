# Enumeration inventory — v0.10.0

This is the first reproducible broad literal inventory, **not static acceptance**. Source hash in [catalogue](../../catalogues/a144-enum-inventory-v0.10.json). Local scan of the original a144 bundle reached all 34,803 function boundaries without reported literal decoding errors for the selected object constructors.

| Candidate class | Total | Named nearby | Unnamed | Layout-like | Animation-like | Review-first |
|---|---:|---:|---:|---:|---:|---:|
| Integer | 1,615 | 1,212 | 403 | 818 | 385 | 412 |
| String | 823 | 506 | 317 | 23 | 0 | 800 |
| Total | 2,438 | 1,718 | 720 | 841 | 385 | 1,212 |

The 1,212 review-first count happens to equal the earlier integer named count; they are different sets. All 2,438 candidates still need dispositions. No heuristic category is automatically excluded. Sixteen immediate switch sites identified, not all branches or switch tables decoded.

## Reproduce locally

Use your legitimately obtained plugin. Extract index.android.bundle without executing it, verify the hash, then run:

```sh
python tools/inventory_hbc_enums.py /path/to/index.android.bundle > enum-inventory.local.json
```

The tool records function ID, instruction offset, object type, candidate name, assignment offset, entry count and heuristic category. It does not export raw literal values. Keep generated ledgers local until reviewed. Candidate identity is source hash + function + offset; names can be reused in distinct namespaces. The scan is bounded to homogeneous integer/string buffered objects of 2–200 entries. The nearby name is a heuristic, not verified register data flow.

## Selected newly documented tables

### diffRes

Function 20357, instruction offset 161. app-internal map-difference result enum; not the RPC result discriminator. Static literal evidence only.

| Key | Value |
|---|---|
| `noDiff` | `0` |
| `getDiff` | `1` |
| `resetDiff` | `2` |
| `getMap` | `3` |

### updateRes

Function 20357, instruction offset 185. app-internal map update result enum. Static literal evidence only.

| Key | Value |
|---|---|
| `noUpdate` | `0` |
| `hasUpdate` | `1` |
| `reUpdate` | `2` |

### BlockBubbleShowInfo

Function 10677, instruction offset 1237. map annotation visibility bitmask. Static literal evidence only.

| Key | Value |
|---|---|
| `NONE` | `0` |
| `DISPLAYNAME` | `1` |
| `CLEANMODE` | `2` |
| `CLEANSEQUENCE` | `4` |
| `FLOORMATERIAL` | `8` |

### RepeatMode

Function 9929, instruction offset 783. application scheduling labels. Static literal evidence only.

| Key | Value |
|---|---|
| `Once` | `Once` |
| `Everyday` | `Everyday` |
| `Weekdays` | `Weekdays` |
| `Weekends` | `Weekends` |
| `Holidays` | `HOLIDAY` |
| `WorkDays` | `WORKDAY` |

### RepeatIndexMap

Function 9929, instruction offset 807. ordinary scheduling index. Static literal evidence only.

| Key | Value |
|---|---|
| `Once` | `0` |
| `Everyday` | `1` |
| `Weekdays` | `2` |
| `Weekends` | `3` |

### RepeatIndexHolidaysMap

Function 9929, instruction offset 827. alternative holiday-aware scheduling index. Static literal evidence only.

| Key | Value |
|---|---|
| `Once` | `0` |
| `Everyday` | `1` |
| `WORKDAY` | `2` |
| `HOLIDAY` | `3` |

### SmartSceneTemplateID

Function 9990, instruction offset 394. scene template IDs, not raw cleaning mode values. Static literal evidence only.

| Key | Value |
|---|---|
| `NewCommand` | `0` |
| `GlobalClean` | `1` |
| `DiningAreaClean` | `2` |
| `CleanAndMop` | `101` |
| `DeepClean` | `102` |
| `PowerfulClean` | `103` |
| `SlowMop` | `104` |
| `PetAreaClean` | `105` |

### MapEditSteps

Function 14800, instruction offset 700. map-edit UI state. Static literal evidence only.

| Key | Value |
|---|---|
| `SwitchOff` | `0` |
| `NoMap` | `1` |
| `Unsaved` | `2` |
| `Saved` | `3` |
| `Segmented` | `4` |
| `Unknown` | `-1` |

### MapMoreAction

Function 24821, instruction offset 590. map management UI actions. Static literal evidence only.

| Key | Value |
|---|---|
| `Backup` | `0` |
| `Recover` | `1` |
| `Manager` | `2` |

### MapOptions

Function 24934, instruction offset 521. map UI selection; not command IDs. Static literal evidence only.

| Key | Value |
|---|---|
| `AntiClockwise` | `0` |
| `Clockwise` | `1` |
| `Split` | `2` |
| `Merge` | `3` |
| `Rename` | `4` |
| `ForbiddenZone` | `5` |
| `DoorSill` | `6` |
| `Furniture` | `7` |
| `CleanOrder` | `8` |
| `Eraser` | `9` |
| `Floor` | `10` |
| `Carpet` | `11` |
| `Curtain` | `12` |
| `LowerZone` | `13` |
| `TidyUp` | `14` |

### CleanMode

Function 8379, instruction offset 4613. application string enum, distinct from numeric cleaning settings. Static literal evidence only.

| Key | Value |
|---|---|
| `Global_Clean` | `Global_Clean` |
| `Segment_Clean` | `Segment_Clean` |
| `Zone_Clean` | `Zone_Clean` |

### CleanResumeFlag

Function 8379, instruction offset 4633. application resume label. Static literal evidence only.

| Key | Value |
|---|---|
| `None` | `None` |
| `Global_Clean` | `Global_Clean` |
| `Zone_Clean` | `Zone_Clean` |
| `Segment_Clean` | `Segment_Clean` |
| `Quick_Build_Map` | `Quick_Build_Map` |

### BackDockResumeFlag

Function 8379, instruction offset 4729. application resume label. Static literal evidence only.

| Key | Value |
|---|---|
| `None` | `None` |
| `Has` | `Has` |

### MapStatus

Function 8379, instruction offset 4896. application map status. Static literal evidence only.

| Key | Value |
|---|---|
| `None` | `None` |
| `Has_WithoutSegments` | `Has_WithoutSegments` |
| `Has_WithSegments` | `Has_WithSegments` |

### shareViewLoadType

Function 10677, instruction offset 1131. map view data labels. Static literal evidence only.

| Key | Value |
|---|---|
| `ONLOAD_MAP` | `map` |
| `ONLOAD_CARPETMAP` | `carpetMap` |
| `ONLOAD_CHARGER` | `charger` |
| `ONLOAD_OBSTACLE` | `mapObjects` |

### FbzType

Function 10677, instruction offset 1151. application map region labels. Static literal evidence only.

| Key | Value |
|---|---|
| `FBZ_TYPE_REGULAR` | `fbz_type_regular` |
| `FBZ_TYPE_MOPPING` | `fbz_type_mopping` |
| `FBZ_TYPE_CLEANING` | `fbz_type_cleaning` |
| `FBZ_TYPE_CARPET` | `fbz_type_carpet` |
| `RECT_TYPE_CARPET` | `rect_type_carpet` |
| `RECT_TYPE_FBMARK` | `rect_type_fbmark` |

### LoadingStatus

Function 8329, instruction offset 4187. application loading state; spelling preserved. Static literal evidence only.

| Key | Value |
|---|---|
| `LOADING` | `loading` |
| `FAILED` | `failed` |
| `FINISHED` | `finshed` |
| `NOPHOTO` | `nophoto` |
| `DEFAULT` | `default` |

## Dynamic map result namespaces

![Internal map decision tables](../../diagrams/a144/map-result-enums.svg)

These are internal named constants in the same module. Do not assign them to the similarly numbered outer RPC result field without tracing the consuming branches. This is a useful lead, not a completed dynamic patch specification.

## Next

Resolve all candidate dispositions against historical catalogues, trace dynamically populated objects and mixed literals, inspect the immediate-switch target tables and comparison chains, and independently reproduce candidate counts. No runtime activity or firmware acquisition.
