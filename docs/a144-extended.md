# a144 extended static research — v0.2.0

Source: Saros 10R product 146 plugin, hashes in [catalogue](../catalogues/a144-extended-v0.2.json). Readable map parser and Hermes v96 constant objects inspected without execution. All findings static; model/firmware support and hardware accuracy unverified.

## Furniture: separate namespace

Block 25 has a count and fixed 23-byte records. Four XY corners (eight u16 at 0–15), u16 percentage at 16, u8 type/subtype/edit/id/hasangle at 18–22. Coordinates are converted by a divisor of 50 in the official app. The percentage scale is not established.

| Code | Original identifier |
|---:|---|
| 0 | FT_UNKNOWN |
| 43 | FT_TVCABINET |
| 44 | FT_TOILET |
| 45 | FT_BED |
| 46 | FT_SOFA |
| 47 | FT_DINNERTABLE |
| 48 | FT_TEATABLE |
| 49 | FT_SHOECABINET |
| 50 | FT_NIGHTSTAND |
| 51 | FT_WARDROBE |
| 52 | FT_OPENCATTOILET |
| 53 | FT_CATTOILET |
| 54 | FT_PETCAGE |
| 55 | FT_PETWATERLOO |
| 56 | FT_PETBOWL |
| 57 | FT_FLOORMIRROR |
| 58 | FT_CATTREE |
| 59 | FT_DOGTOILET |
| 60 | FT_SQUATTOILET |
| 61 | FT_BATHTUB |
| 62 | FT_STORAGECABINET |
| 63 | FT_LEISURECHAIR |
| 64 | FT_SWIVELCHAIR |
| 65 | FT_LOUNGECHAIR |
| 66 | FT_BARSTOOL |
| 67 | FT_SIDETABLE |
| 68 | FT_PLANT |
| 69 | FT_WEIGHTSCALE |
| 70 | FT_PLAYPEN |
| 71 | FT_CLIMBINGFRAME |
| 72 | FT_EXERCISEEQUIPMENT |
| 73 | FT_FAN |

Function 10677, literal offset 2024. Bed, sofa and table subtype tables at offsets 2129, 2149, 2169. The app infers unknown unedited bed/sofa subtypes from footprint size, then puts edited records into its visible collection and unedited records into a separate hidden collection (parser line 1586). Preserve raw subtype and both collections; do not represent an inferred subtype as robot observation. Furniture has footprint data, not established measured height.

## Obstacle metadata

Block 15 derives stride from count and payload length. At offset 6 it reads u16 percent, at 8 a four-byte avoidance count, not a confidence denominator. Image reference begins at 12; a 16-byte record uses a four-byte reference, longer records may include a 16-byte ASCII reference. Optional 32-bit fields at 28 and 32 remain unknown. Require bounds before interpreting variants. Parser 5075. Never publish real photo identifiers. Older compact layouts require separate handling.

## Other map data

| Block | Finding |
|---:|---|
| 21 | Smart-zone 18-byte stride; ID and four u16 range values, last eight bytes not read |
| 24 | Per-room floor array; 3 plank-style display and 4 tile-style display |
| 32 | Three-byte room ID and direction; app recognises 0/180 vs 90/270 |
| 39 | Separate arrays: 16-byte corners per carpet, then 4-byte mode per carpet |
| 53 | Tidy-zone ID, type and four XY corners |
| 54 | Robot and bin XY, tidy-zone ID, bin ID, variable tag |
| 55 | Variable-length region boundary points; region ID, count, stride then points |

Dirt icon table maps 61–63 to wet and 64 to dry (parser line 1404); not specific substances.

## Additional app enumerations

| Namespace | Numeric meanings |
|---|---|
| DoorSillType | 1 SmartSill, 2 RealSill |
| DoorSillDataType | 1 square bar, 2 threshold stone, 3 sliding rail, 4 round bar |
| CurtainStatus | 0 unknown, 1 impassable, 2 passable |
| TidyupZoneType | 0 TBD, 1 RRShoes, 2 Shoes, 34 Fabrics, 51 Clumps |

The catalogue also records map element and smart bubble bitmasks, mopping, patrol and dock UI constants. These are distinct namespaces; their presence does not establish a wire field or capability. Threshold height units remain unknown.

## Next steps

Trace enum consumers (especially missed-cleaning reasons, low-space type, mop errors, threshold units and obstacle percentage); compare model-specific definitions with actual captured map blocks; validate using passive telemetry and safe synthetic fixtures. No robot commands or camera activation in this investigation.
