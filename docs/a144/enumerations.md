# a144 enumeration audit (v0.3)

[Machine-readable catalogue](../../catalogues/a144-enums-v0.3.json). All entries are static source findings; no assertion of support or permission to send commands. Source hashes and function offsets are in JSON. Prior furniture and sensor tables remain in v0.2 and v0.1. The capability table contains 108 names, 107 distinct indices. Index 89 is shared by two identifiers; do not resolve by guessing. No actual robot capability values collected.

## NewFeatureStrBit

Hermes function 5622, literal offset 182. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `SupportSilentOta` | 6 |
| `TwoKeyRealTimeVideo` | 32 |
| `TwoKeyRTVInCharging` | 33 |
| `DirtyReplenishClean` | 34 |
| `AutoDelivery` | 35 |
| `AvoidCollisionMode` | 36 |
| `VoiceControl` | 37 |
| `NewEndpoint` | 38 |
| `PumpingWater` | 39 |
| `CornerMopStrech` | 40 |
| `HotWashTowel` | 41 |
| `FloorDirCleanAnyTime` | 42 |
| `PetSuppliesDeepClean` | 43 |
| `MopShakeWaterMax` | 45 |
| `CustomCleanModeCount` | 51 |
| `ExactCustomMode` | 47 |
| `CarpetCustomClean` | 49 |
| `PetSnapshot` | 50 |
| `NewAIRecognition` | 52 |
| `AutoCollection2` | 53 |
| `RightBrushStretch` | 54 |
| `SmartCleanModeSet` | 55 |
| `DirtyObjectDetect` | 56 |
| `NoNeedCarpetPressSet` | 57 |
| `VoiceControlLed` | 58 |
| `WaterLeakCheck` | 60 |
| `MinBattery15ToCleanTask` | 62 |
| `GapDeepClean` | 63 |
| `ObjectDetectCheck` | 64 |
| `IdentifyRoom` | 66 |
| `Matter` | 67 |
| `workdayHoliday` | 69 |
| `CleanDirectStatus` | 70 |
| `MapEraser` | 71 |
| `OptimizeBattery` | 72 |
| `ActivateVideoChargingAndStandby` | 73 |
| `CarpetLongHaired` | 75 |
| `CleanHistoryTimeLine` | 76 |
| `MaxZoneOpened` | 77 |
| `ExhibitionFunction` | 78 |
| `LdsLifting` | 79 |
| `AutoTearDownMop` | 80 |
| `SamllSideMop` | 81 |
| `SupportSideBrushUpDown` | 82 |
| `DryIntervalTimer` | 83 |
| `UVCSterilize` | 84 |
| `MidwayBackToDock` | 85 |
| `SupportMainBrushUpDown` | 86 |
| `EggDanceMode` | 87 |
| `MechanicalArmMode` | 89 |
| `TidyupZones` | 89 |
| `CleanTimeLine` | 91 |
| `CleanThenMopMode` | 93 |
| `TypeIdentify` | 94 |
| `SupportGetParticularStatus` | 96 |
| `ThreeDMappingInnerTest` | 97 |
| `SyncServerName` | 98 |
| `ShouldShowArmOverLoad` | 99 |
| `CollectDustCountShow` | 100 |
| `supportApiAppStopGrasp` | 101 |
| `CtmWithRepeat` | 102 |
| `SideBrushLiftCarpet` | 104 |
| `DetectWireCarpet` | 105 |
| `WaterSlideMode` | 106 |
| `SoakAndWash` | 107 |
| `CleanEfficiency` | 108 |
| `BackWashNewSmart` | 109 |
| `DualBandWiFi` | 110 |
| `ProgramMode` | 111 |
| `CleanFluidDelivery` | 112 |
| `CarpetLongHairedEx` | 113 |
| `OverSeaCTM` | 114 |
| `FullDuplesSwitch` | 115 |
| `LowAreaAccess` | 116 |
| `FollowLowOBS` | 117 |
| `TwoGearsNoCollision` | 118 |
| `CarpetShapeType` | 119 |
| `SRMap` | 120 |
| `ProductExperienceImprovement` | 121 |
| `FloorPlanMap` | 122 |
| `InvasionDetection` | 125 |
| `RollerMop` | 128 |
| `ChangeMop` | 129 |
| `ForbidPureMop` | 130 |
| `DynamicObstacleSupplementaryClean` | 131 |
| `ZoneReplenishClean` | 132 |
| `ExhibitionForDanceAndPick` | 133 |
| `DockIndependentMopWash` | 134 |
| `IntelligentObjectSearch` | 135 |
| `StairDoorSill` | 136 |
| `NoMopAvoidStroll` | 137 |
| `Curtain` | 138 |
| `SupportRetractableMop` | 139 |
| `SupportMultipleDNDTimePeriods` | 140 |
| `IOTBaseMsg` | 141 |
| `VibrateMop` | 142 |
| `CancelOneTimeSweepThenMop` | 143 |
| `SupportAiWashTowel` | 144 |
| `ShowSewageBoxCleanState` | 145 |
| `SupportBaiduVoiceControl` | 146 |
| `CarpetStairClean` | 147 |
| `SupportWashPhasePumping` | 148 |
| `SupportDownLoadVoiceOTAUrl` | 149 |
| `SupportOnlySmartWashTowel` | 150 |
| `SupportAppBackupAndRestore` | 151 |
| `PatrolPhotoStorageOptimization` | 152 |
| `SupportCleanBeforeDustCollection` | 153 |
| `ZoneReplenishCleanSwitch` | 154 |

## RobotStateCode

Hermes function 8329, literal offset 1561. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `UNKNOWN` | 0 |
| `INITIAL` | 1 |
| `SLEEPING` | 2 |
| `WAITING` | 3 |
| `REMOTE` | 4 |
| `CLEAN` | 5 |
| `BACK_TO_DOCK` | 6 |
| `SEARCH_FOR_DOCK` | 7 |
| `CHARGING` | 8 |
| `CHARGE_ERROR` | 9 |
| `PAUSE` | 10 |
| `SPOT_CLEAN` | 11 |
| `MALFUNCTIONING` | 12 |
| `PREPARE_SHUTDOWN` | 13 |
| `UPDATING` | 14 |
| `RUB_TO_DOCK` | 15 |
| `GOTO_TARGET` | 16 |
| `ZONED_CLEAN` | 17 |
| `SEGMENT_CLEAN` | 18 |
| `ZONED_PAUSE` | 99 |
| `FULL_CHARGE` | 100 |
| `OFF_LINE` | 101 |
| `UNKNOWN_STATUES` | 102 |

## InCleaningStatus

Hermes function 8329, literal offset 1581. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `COMPLETE` | 0 |
| `GLOBAL_CLEAN_NOT_COMPLETE` | 1 |
| `ZONE_CLEAN_NOT_COMPLETE` | 2 |
| `SEGMENT_CLEAN_NOT_COMPLETE` | 3 |

## mapOpErrorCode

Hermes function 8329, literal offset 1637. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `VENDOR_ERROR_CODE` | -10000 |
| `PROCESS_BUSY_ERROR_CODE` | -10001 |
| `ERROR_ACCESS_DENIED` | -10002 |
| `ERROR_ACTION_LOCKED` | -10003 |
| `ERROR_ACTION_TIMEOUT` | -10004 |
| `PARAM_ERROR` | -10005 |
| `OPERATION_FAILED` | -10006 |
| `BAD_REQUEST` | -10007 |

## CleanTypeCode

Hermes function 8329, literal offset 3354. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `CLEAN_TYPE_ALL_ZONE` | 1 |
| `CLEAN_TYPE_DRAW_ZONE` | 2 |
| `CLEAN_TYPE_SELECT_ZONE` | 3 |
| `CLEAN_TYPE_QUICK_BUILD` | 4 |
| `CLEAN_TYPE_VIDEO_PATROL` | 5 |
| `CLEAN_TYPE_PET_PATROL` | 6 |
| `CLEAN_TYPE_OBJECT_PATROL` | 10 |

## WashPhase

Hermes function 8379, literal offset 477. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `PUMPING` | 17 |
| `RUNNING` | 11 |

## SpecialInfoType

Hermes function 8379, literal offset 4974. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `Timer` | 1 |
| `DryRemainTime` | 2 |
| `PureClean` | 3 |
| `PureMop` | 4 |
| `WaitCharge` | 5 |
| `UnsaveMapReason` | 6 |
| `HasNewMap` | 7 |
| `CleanMopWithCleanRouteFast` | 8 |
| `MaxPlus` | 9 |

## UnsaveMapReason

Hermes function 8379, literal offset 4998. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `Saved` | 0 |
| `ChargerOffset` | 1 |
| `Relocation` | 2 |
| `ReachMaxFloorCount` | 3 |
| `Unfinished` | 4 |
| `DidNotStartFromCharger` | 5 |
| `DidNotReturnToCharger` | 6 |
| `MapSaveNoOpen` | 7 |
| `MapMess` | 8 |

## UnsaveMapHandle

Hermes function 8379, literal offset 5018. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `Ignore` | 0 |
| `Update` | 1 |
| `Load` | 2 |
| `Done` | 3 |

## ZoneCleanSubType

Hermes function 8379, literal offset 5038. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `Normal` | 0 |
| `SmartCommand` | 1 |
| `Furniture` | 2 |
| `Replenishment` | 3 |

## RRHomeSecStatus

Hermes function 8379, literal offset 5080. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `RRHomeSecStatusDisconnected` | 0 |
| `RRHomeSecStatusConnected` | 1 |
| `RRHomeSecStatusDisconnecting` | 2 |

## DustCollectionModeSettingMap

Hermes function 8615, literal offset 404. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `DustCollectionModeSmart` | 0 |
| `DustCollectionModeQuick` | 1 |
| `DustCollectionModeDaily` | 2 |
| `DustCollectionModeStrong` | 3 |
| `DustCollectionModeMax` | 4 |

## WashTowelModeMap

Hermes function 8615, literal offset 622. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `WashTowelModeQuick` | 0 |
| `WashTowelModeDaily` | 1 |
| `WashTowelModeDeep` | 2 |
| `WashTowelModeSuperDeep` | 8 |
| `WashTowelModeSmart` | 10 |

## BackWashModeMap

Hermes function 8615, literal offset 840. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `BackWashModeByTime` | 0 |
| `BackWashModeByRoom` | 1 |
| `BackWashModeNewSmart` | 2 |

## AvoidCollisionMode

Hermes function 8615, literal offset 860. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `AvoidModeNone` | 0 |
| `AvoidModeNormal` | 1 |
| `AvoidModeSensitive` | 2 |

## HotWashTowelMode

Hermes function 8615, literal offset 1086. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `HotWashModeNormal` | 0 |
| `HotWashModeWarm` | 1 |
| `HotWashModeHot` | 2 |
| `HotWashModeSteam` | 3 |
| `HotWashModePetSteam` | 4 |

## CleanModeTabType

Hermes function 8881, literal offset 1952. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `NONE` | 0 |
| `SMART` | 1 |
| `PURE_MOP` | 2 |
| `PURE_CLEAN` | 3 |
| `CLEAN_MOP` | 4 |
| `CUSTOM` | 5 |

## MultiFloorCode

Hermes function 10171, literal offset 504. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `Success` | 1 |
| `IsCurrentMap` | 0 |
| `Failed` | -1 |
| `LoadMapDuplicated` | -100 |
| `DeviceNotAvaliable` | -101 |

## CarpetEditMode

Hermes function 10650, literal offset 605. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `CarpetIgnore` | 1 |
| `CarpetAdd` | 2 |
| `CarpetMode` | 4 |

## PanStatus

Hermes function 10677, literal offset 1111. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `MAP_VIEWING_NONE` | 0 |
| `MAP_VIEWING_FIT` | 1 |
| `MAP_VIEWING_MOVED` | 2 |
| `MAP_VIEWING_SCALED` | 3 |

## CleanRectType

Hermes function 10677, literal offset 1197. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `Normal` | 0 |
| `Extra` | 1 |

## RobotAnimationStatus

Hermes function 10677, literal offset 1217. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `DEFAULT` | 0 |
| `PAUSED` | 1 |
| `ANIMATING` | 2 |

## BlockMode

Hermes function 10677, literal offset 1260. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `NONE` | 0 |
| `BLOCK_ENABLE` | 1 |
| `SINGLE_SEL` | 2 |
| `BLANK_TAP_RESET` | 4 |

## ObstacleShowFlag

Hermes function 10677, literal offset 1280. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `NONE` | 0 |
| `SHOW_BUBBLE` | 1 |
| `ONLY_GENERAL` | 2 |
| `DEBUG_INFO` | 4 |
| `TIDY_PHOTO` | 8 |

## BlockZoneType

Hermes function 10677, literal offset 1946. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `NONE` | 0 |
| `BLOCK_CLEAN` | 1 |
| `BLOCK_EDIT` | 2 |
| `ZONE_EDIT` | 3 |
| `ZONE_CLEAN` | 4 |

## DebugInfoType

Hermes function 10677, literal offset 15589. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `NONE` | 0 |
| `BRUSH` | 1 |
| `MOPERR` | 2 |
| `STEER` | 4 |
| `SENSOR_BUMPER` | 8 |
| `SENSOR_LDS` | 16 |
| `HIDE_PLAN_BG` | 32 |

## CleanSettingMode

Hermes function 11127, literal offset 404. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `SilentClean` | 101 |
| `StandardClean` | 102 |
| `StrongClean` | 103 |
| `MaxClean` | 104 |
| `NoClean` | 105 |
| `MaxPlus` | 108 |
| `SmartClean` | 110 |

## WaterSettingMode

Hermes function 11127, literal offset 428. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `NoWater` | 200 |
| `LowWater` | 201 |
| `MediumWater` | 202 |
| `HighWater` | 203 |
| `Custom` | 207 |
| `MaxWater` | 208 |

## MopSettingMode

Hermes function 11127, literal offset 452. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `Normal` | 300 |
| `Intensive` | 301 |
| `SlowIntensive` | 303 |
| `Fast` | 304 |

## MopTypesMode

Hermes function 11127, literal offset 476. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `Strong` | 1 |
| `AbsorbWater` | 2 |
| `Normal` | 3 |
| `Custom` | 6 |
| `Smart` | 7 |

## MopPowersMode

Hermes function 11127, literal offset 500. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `Normal` | 1 |
| `Weak` | 2 |
| `Strong` | 3 |
| `Max` | 4 |
| `Custom` | 5 |
| `Smart` | 6 |

## GarnetMopMode

Hermes function 11127, literal offset 524. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `Dry` | 3 |
| `Normal` | 1 |
| `Wet` | 2 |

## WashPageType

Hermes function 17212, literal offset 597. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `WashTowelFreq` | 1 |
| `washTowelMode` | 2 |
| `washTowelTemp` | 3 |

## CleanTabMode

Hermes function 17475, literal offset 491. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `CleanThenMop` | 100 |
| `Custom` | 101 |
| `Smart` | 102 |
| `PureClean` | 103 |
| `PureMop` | 104 |
| `CleanAndMop` | 105 |

## CarPetCleanModeSettingMap

Hermes function 17779, literal offset 212. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `CarpetDynamicAdaptionMode` | 3 |
| `CarpetIgnoreMode` | 2 |
| `CarpetSelfAdaptionMode` | 1 |
| `CarpetAvoidMode` | 0 |

## CarpetTypeID

Hermes function 17779, literal offset 1158. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `IdentifyMin` | 56 |
| `IdentifyMax` | 205 |
| `CustomMin` | 206 |
| `CustomMax` | 255 |

## CarpetShape

Hermes function 17779, literal offset 1178. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `Rectangle` | 0 |
| `Ellipse` | 1 |

## CarpetPileType

Hermes function 17779, literal offset 1198. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `Unkonwn` | 0 |
| `None` | 1 |
| `Short` | 2 |
| `Medium` | 3 |
| `Long` | 4 |

## CarpetSettingMode

Hermes function 31516, literal offset 659. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `SweepOnly` | 1 |
| `Cross` | 2 |
| `Avoid` | 3 |
| `Ignore` | 4 |

## CleanFluidType

Hermes function 32055, literal offset 308. Wire binding unverified.

| Identifier | Value |
|---|---:|
| `GROUND` | 0 |
| `OIL` | 1 |

