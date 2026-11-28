# Protocol findings — static evidence

Source hashes, function IDs and exact parser line references in [catalogue](../catalogues/protocol-v0.1.json). a144 is Saros 10R, observed product ID 146. No hardware verification claimed.

## Sensor block 51

Little-endian u16 X/Y at offsets 0/2, sensor type at 4, status at 5. Shared decoder uses u32 count and derives stride from payload size/count. No individual timestamp established. Never confuse obstacle code 51 with map block 51.

| Type | Sensor | Status | Icon |
|---:|---|---:|---|
| 1 | bumper | 1 | left_h |
| 1 | bumper | 2 | center_h |
| 1 | bumper | 3 | right_h |
| 1 | bumper | 4 | left_l |
| 1 | bumper | 5 | center_l |
| 1 | bumper | 6 | right_l |
| 1 | bumper | 7 | left_h |
| 1 | bumper | 8 | center_h |
| 1 | bumper | 9 | right_h |
| 1 | bumper | 10 | left_l |
| 1 | bumper | 11 | center_l |
| 1 | bumper | 12 | right_l |
| 2 | lds | 13 | lds_none |
| 2 | lds | 14 | lds_up |
| 2 | lds | 15 | lds_down |
| 3 | mbrush | 16 | mbrush_up |
| 3 | mbrush | 17 | mbrush_down |

Bumper display groups 1–3 red, 4–6 black, 7–12 gray; no physical severity interpretation established.

## Obstacle classifications

| Code | English gloss | Resource suffix |
|---:|---|---|
| 0 | Cable | xian |
| 1 | Pet waste | baba |
| 2 | Shoe | shoe |
| 3 | Base | dizuo |
| 4 | Base | dizuo |
| 5 | Power strip | chapai |
| 9 | Scale | tizhongcheng |
| 10 | Plant | zhiwu |
| 18 | Unresolved | title18 |
| 25 | Ramp | poqi |
| 26 | Horizontal bar | henggan |
| 27 | Horizontal bar | henggan |
| 34 | Plant | zhiwu |
| 42 | Generic obstacle | title |
| 48 | Loose wire | loosewire |
| 49 | Cat | cat |
| 50 | Dog | dog |
| 51 | Curled fabric | curledfabric |
| 54 | Floor mirror | floormirror |
| 65 | Green plant | greenplant |
| 66 | Curled fabric | curledfabric |
| 67 | Thin hanger | thinhanger |
| 69 | Plastic bag | plasticbag |
| 70 | Paper bag | paperbag |
| 81 | Card | card |

66 and 81 additional in a144. English glosses provisional; detection accuracy unverified.

## Shared block inventory

| Block | Identifier |
|---:|---|
| 1 | charger |
| 2 | map |
| 3 | path |
| 4 | pathGoto |
| 5 | pathGotoPlan |
| 6 | zones |
| 7 | target |
| 8 | robot |
| 9 | fbzs |
| 10 | walls |
| 11 | blocks |
| 12 | mfbzs |
| 13 | obstaclesOld |
| 14 | ignoredObstaclesOld |
| 15 | obstacles |
| 16 | ignoredObstacles |
| 17 | carpetMap |
| 18 | mopPath |
| 19 | cfbzs |
| 20 | pathType |
| 21 | smartZones |
| 22 | customCarpet |
| 23 | clfbzs |
| 24 | floorMap |
| 25 | furnitures |
| 26 | dockType |
| 27 | enemies |
| 28 | dsfbz |
| 29 | stuckpts |
| 30 | clffbz |
| 31 | smartds |
| 32 | flDirec |
| 33 | date |
| 34 | nonceData |
| 36 | extZones |
| 37 | patrol |
| 38 | petPatrol |
| 39 | modeCarpet |
| 41 | stroyPt |
| 42 | dirtyRect |
| 43 | ignoreDirtyRect |
| 44 | brushPt |
| 45 | dirtyNew |
| 46 | mopErrPt |
| 47 | eraserZone |
| 48 | longCarpet |
| 49 | dsSides |
| 50 | steeringPt |
| 51 | sensorInfo |
| 52 | lowSpaces |
| 53 | tidyZones |
| 54 | garbage |
| 55 | zoneLines |
| 57 | pathArg |
| 58 | objPatrol |
| 59 | curtain |
| 60 | missZone |
| 99 | dsTypeHeight |
| 1024 | digest |

## a144 payload summaries

| Block | Meaning | Fields | Parser line |
|---:|---|---|---:|
| 29 | Stuck points | u16 x,y,value (unknown) | 5269 |
| 41 | Cleaning problem locations | u16 x,y; u32 code | 5416 |
| 42 | Dirty regions | u16 type; 8 u16 coordinates | 5433 |
| 43 | Ignored dirty regions | u16 type; 8 u16 coordinates | 5447 |
| 44 | Extendable side brush positions | u16 x,y | 5461 |
| 45 | Dirt regions with photo references | u16 type; 8 u16 coordinates; 16-byte image ID; optional u8 status at 34 | 5476 |
| 46 | Mop error points | u8 error,suberror; u16 x,y | 5495 |
| 48 | Long-pile carpet counts | u32 id,total,longhaired | 5528 |
| 50 | Servo raise/lower points | u16 x,y; u8 type | 5568 |
| 51 | Sensor debug info | u16 x,y; u8 type,status | 5586 |
| 52 | Low clearance | u32 type; 8 u16 coordinates | 5606 |
| 57 | Path angles | u32 raw; units unknown | 5691 |
| 59 | Curtains | 8 u16 coordinates; u16 status,count | 5721 |
| 60 | Missed cleaning regions | u8 id,reason,count,seqtype; u16 fan,water,mop,moptype; 8 u16 coordinates; u8 repeat-clean state at 28; optional mopPower at 30 | 5737 |
| 99 | Threshold type/height | 8 u16 coordinates; u32 height; u16 type; units unknown | 5771 |

## Hardware and cleaning

See catalogue for 36 shared UI states, 19 cleaning constants, two wash phases and five dock return substates. Servo icons: 0 down, 1 threshold, 2 carpet, 3 stuck. Debug bits: 1 brush, 2 mop error, 4 steer, 8 bumper, 16 LDS, 32 hide plan background. UI mappings do not authorise commands or prove firmware support.
