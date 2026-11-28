# a144 static follow-up — v0.8.0

Source hashes, offsets and full data in [catalogue](../../catalogues/a144-static-v0.8.json). All findings static. No robot requests.

## 1. Selective status ordering

Function 8379 builds an ordered map at offsets 2104–3064; stores it at 3091. Functions 8455/8456 construct a BigInt using insertion index. Padding to 16 hexadecimal digits is visible, but exact chunk mask/shift constants remain to be independently confirmed. No wire selector generator in this release.

![Selective-status layout](../../diagrams/a144/particular-status-order.svg)

| Index | Name |
|---:|---|
| 0 | State |
| 1 | Battery |
| 2 | CleanTime |
| 3 | CleanArea |
| 4 | ErrorCode |
| 5 | InCleaning |
| 6 | InReturning |
| 7 | InFreshState |
| 8 | LabStatus |
| 9 | WaterBoxStatus |
| 10 | BackType |
| 11 | WashPhase |
| 12 | WashReady |
| 13 | WashStatus |
| 14 | FanPower |
| 15 | DNDEnabled |
| 16 | MapStatus |
| 17 | Locating |
| 18 | LockStatus |
| 19 | WaterBoxMode |
| 20 | DistanceOff |
| 21 | WaterBoxCarriageStatus |
| 22 | MopForbiddenEnable |
| 23 | CameraStatus |
| 24 | HomeSecConnectStatus |
| 25 | EnableHomeSecPassword |
| 26 | MonitorStatus |
| 27 | AdbumperStatus |
| 28 | WaterShortage |
| 29 | DockType |
| 30 | DustCollectionStatus |
| 31 | DustCollectionSwitchStatus |
| 32 | AvoidCount |
| 33 | MopMode |
| 34 | VoiceChatStatus |
| 35 | DebugMode |
| 36 | NavDuringwarmup |
| 37 | CollisionAvoidStatus |
| 38 | SwitchMapMode |
| 39 | DockError |
| 40 | ChargingStatus |
| 41 | UnsaveMapReason |
| 42 | UnsaveMapFlag |
| 43 | DryStatus |
| 44 | RemainDryTime |
| 45 | CleanPercent |
| 46 | ExtraTime |
| 47 | RobotSensorStatus |
| 48 | DockSensorStatus |
| 49 | RobotCommonStatus |
| 50 | LastCleanTime |
| 51 | CornerCleanMode |
| 52 | ReplenishCurrentMode |
| 53 | CleanRepeatTimes |
| 54 | RemainKeepCleaningTime |
| 55 | SubdivisionSetCount |
| 56 | IsExitDock |
| 57 | SterilizeStatus |
| 58 | RemainSterilizeTime |
| 59 | DTofStatus |
| 60 | CleanSequenceType |
| 61 | CleaningInfo |
| 62 | CleanTidyStatus |
| 63 | AssistCleanStatus |
| 64 | Events |
| 65 | PetReminding |
| 66 | SubErrorCode |
| 67 | CleanMopType |
| 68 | InMotionState |

## 2. Additional timeline-related display definitions

Function 8383 contains wash submode labels: 6 water-system self-cleaning, 7 water-system drain, 9 remaining water draining, 12 sewage box draining, 14 replenishing water. These are resource-name interpretations, not established timeline event IDs or wash_status values. Full timeline payload and time units remain open.

## 3. Dynamic map

Function 10386 checks result discriminator, nonce and diff; result 0 with matching nonce and present diff invokes _checkMapDiff. Separate result 1/2 branches can trigger refresh. Function 10388 reads count for selected IDs. Function 10391 reads data/start/len and may apply an inline path update (ID 3), retrieve dynamic data or request a full map. Function 10393 compares robot x/y/angle and emits an update if changed. Do not interpret a missing layer as deletion.

## 4. Dock component status

Function 17207 maps component status and global error code separately. Clean-water raw status 1, dirty-water raw status 1, dust-bag raw status 1 and detergent raw status 1 have exception labels; hatch status 2/4 has an exception label. Global error codes 38/48, 39/49, 34/46 are used respectively in the clean-water, dirty-water and dust-bag branches. Do not merge these namespaces or infer all other states are normal.

## 5. Cleaning estimate units

Function 25944 copies response fields into view state. Function 25942 divides total area by 1,000,000 or calls fromSqmmToSqm; derives cleaned area by subtraction. Remaining time uses fromSecToMin or seconds label; derives elapsed estimate by subtraction. Clean time rate labelled s/m². Remaining battery, battery consumption rate and progress labelled %. Exact battery-rate denominator, total_battery unit and firmware accuracy remain open.

![Estimate conversion](../../diagrams/a144/estimate-units.svg)

## 6. Native libraries

The supplied a144 plugin has zero .so files; the base APK has 91 arm64-v8a .so members. Six selected libraries hashed and inspected using readelf dynamic dependencies and exports. This is first-pass triage, not native function reverse engineering.

| Library | Evidence |
|---|---|
| `libappmodules.so` | React Native app module dependencies; native device codegen dependency; not proof of robot protocol implementation |
| `libffavc.so` | Export Java_org_ffavc_DecoderFactory_GetHandle |
| `libhermesworker.so` | Depends on Hermes and JSI; exports worker runtime create/destroy, script and function call JNI interfaces |
| `libjingle_peerconnection_so.so` | Peer connection library; linked OpenSLES |
| `librrc_native.so` | React rendering and mapbuffer dependencies; mapbuffer does not establish robot map decoding |
| `librrcodec.so` | JNI_OnLoad export, dynamically registered JNI candidate; function bodies not audited |

The Hermes worker exports native runtime and function-call interfaces. The codec library exports JNI_OnLoad; the next pass should trace its registrations and Java callers, then review native function bodies. No assumption of firmware contents or video bypass functionality.

## Firmware acquisition

See [read-only acquisition guide](../firmware-acquisition.md). The firmware metadata endpoint is device-specific; an actual firmware package is not yet obtained.

## Remaining work

Timeline payloads, dynamic map full patch structure, complete dock/error mappings, selector chunk constants, native call graph and firmware internals remain open. Static evidence is not runtime confirmation.
