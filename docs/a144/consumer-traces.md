# a144 capability and telemetry consumer traces — v0.4.0

Static analysis of the same product 146 bundle; SHA-256 in [catalogue](../../catalogues/a144-consumers-v0.4.json). No robot requests or execution. Findings derived from targeted disassembly, not a complete independently validated disassembly.

## Capability encoding

Function 5803 is registered under isNewFeatureStrSupport (function 5623, offset 3801). Index i selects hexadecimal digit floor(i/4) from the right and tests bit i modulo 4. The app falls back to false for missing/empty digits; the independent research helper returns unknown instead when a digit is absent or data is invalid.

![Hex feature layout](../../diagrams/a144/capability-hex.svg)

The initial-status consumer (171) reads feature_info, new_feature_info and new_feature_info_str separately. Function 106 copies featureSet and newFeatureSet from another data source. Keep the numeric masks separate from the string field. The wrapper getInitStatus is referenced but transport parameters are not yet proven.

| Index | Example | Evidence |
|---:|---|---|
| 79 | LiDAR lift capability | 5845 calls 5803 with LdsLifting |
| 86 | Main brush lift | 33707 calls helper with SupportMainBrushUpDown |
| 148 | Pumping wash phase | 5867 tests helper OR named model exceptions |

These are actual consumer bindings, not proof the corresponding bits are set on your robot. Some older predicates use hardcoded masks, extra checks or model exceptions; the complete UI behaviour cannot be represented by the bit table alone.

Additional legacy checks: 0 volume in call (5759), 3 carpet deep cleaning (5762), 8 fast route (5765), 9 cliff zone (5766), 25 dynamic skip (5790), 33 two-key real-time video in charging (5796), 48 video patrol (5802). These are separate from the v0.3 named constant table; no feature activation or privacy bypass is implemented.

## Packed status: dss

Function 8423, offsets 118–415. All fields are raw numeric values. Low two bits equal 2 produces isAMReady before an optional model-dependent override. No assertion of what AM stands for.

![dss bit layout](../../diagrams/a144/dss.svg)

| Bits (LSB=0) | Field |
|---|---|
| 0–1 | isAMReady_raw |
| 2–3 | clearWaterBoxStatus |
| 4–5 | dirtyWaterBoxStatus |
| 6–7 | dustBagStatus |
| 8–9 | waterBoxFilterStatus |
| 10–11 | cleanFluidStatus |
| 12–14 | hatchDoorStatus |
| 15–16 | dockCoolFanStatus |
| 17–18 | oilCleanFluidStatus |

## Packed status: rss

Function 8423 offsets 421–493.

![rss layout](../../diagrams/a144/rss.svg)

Bits 2, 3 and 4 correspond to roller, guiding gutter and sewage box respectively. Polarity is not established.

## Wash status

Function 8423 offsets 499–564: low byte is washingTaskStatus, upper value is washingMode, and wash_phase is copied separately. Do not bind mode values to the earlier wash settings table until consumers are traced.

![Wash status](../../diagrams/a144/wash-status.svg)

## Mop changes and cleaning information

Function 8393 offsets 172–201 extracts changingMopStatus from common_status bits 16–18.

![Common status](../../diagrams/a144/common-status.svg)

It also reads the nested cleaning_info object's segment_id, target_segment_id, fan_power, water_box_status, mop_mode, mop_type and mop_power (offsets 207–616). The app uses -1 for missing values and may transform display settings by model. It computes a derived state before looking up display names; raw and computed state namespaces must be retained.

## Drying timer

Function 8409 divides its dryRemainTime display variable by 60 and 3600 to format minutes or hours. Thus that variable is in seconds. Function 8423 resets it when rdt is falsy, but the positive assignment from wire data has not been traced. The raw rdt scaling remains unconfirmed.

## Reproduce without a robot

Run the offline unit tests. Use the independent [decode_status.py](../../tools/decode_status.py) helper only for supplied data. A missing field is unknown, never a feature-enable or safe-state signal. Compare actual telemetry later, preserve source model and firmware, and do not enable controls on these static findings alone.
