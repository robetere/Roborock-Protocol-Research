# Read-oriented RPC consumer audit — v0.6.0

The original 134 name-based read candidates are all represented in this audit ledger. 118 match 105 exported wrapper names; 95 have at least one function containing both a wrapper-property read and a result-property read. These are search hints, not verified call chains. Three function headers remain unresolved (647, 2423, 12623). 26 selected response consumers were manually examined (includes revisits to v0.5); five capability gates traced. No hardware verification.

[Machine-readable catalogue](../../catalogues/a144-read-consumers-v0.6.json) includes source hashes, wrapper reference counts, candidate function IDs and explicit unknowns.

## Response traces

| Method | Consumer functions | App parameter shape | Response fields | Interpretation / limits |
|---|---|---|---|---|
| `get_debug_voxel_map` | 25554 | `[]` | `result.status` | Copied to tofStatus (25554:99–133). No voxel geometry or point-cloud response is demonstrated. Debug status, not an established safe getter. |
| `get_rt_clean_detail` | 17502 | `argument object` | `result.more`, `result.events` | App constructs type=0 and from based on respFrom/respNum, with backToFront override; historical branch separate. Event item schema and pagination units untraced. |
| `get_clean_detail` | 17502, 31107 | `argument object` | `result.events`, `result.more` | Historical consumer creates begin from startTime, type=0, id=0, from offset; sorts events. In 31107 response also references begin/from/num; nesting requires further trace. |
| `get_type_identify_description` | 26415 | `argument object` | `result.data`, `result.more`, `result.version` | Consumer accumulates pages and tracks version/from (26415:163–576). Data entries and version semantics unresolved; may contain user-specific text. |
| `get_dust_collection_switch_status` | 15797 | `[]` | `result.status` | Cached dustStatus; validation includes numeric checks; polarity not established. |
| `get_auto_delivery_cleaning_fluid` | 15804 | `{}` | `result.status` | Numeric status cached as fluidStatus; not remaining detergent quantity. |
| `get_collision_avoid_status` | 24010, 32121 | `[]` | `result.status` | UI mode and switch derived from same value, switch compares to 1; missing numeric mode may default to AvoidModeNormal; never use UI default as observed safety state. |
| `get_optimize_battery_status` | 24273 | `{}` | `result.status` | App sets optimizeBatteryEnabled using comparison to 1 (103–120). Configuration, not battery health. |
| `get_gap_deep_clean_status` | 24506 | `{}` | `result.status` | App compares to 1 for gapDeepCleanEnabled (135–164). |
| `get_handle_leak_water_status` | 25327 | `{}` | `result.status` | App compares to 1 for waterLeakEnabled (43–60). This indicates enabled setting, not a detected leak. |
| `get_wash_towel_mode` | 15778 | `{}` | `result.wash_mode` | Cached mode field. Do not equate with live wash phase. |
| `get_wash_water_temperature` | 15782 | `{}` | `result.wash_water_temperature` | Temperature setting field, not a measured water temperature; units/enum binding unverified. |
| `get_dust_collection_mode` | 15789 | `[]` | `result.mode` | Mode value cached; not proof of current dust-collection operation. |
| `get_smart_wash_params` | 15786 | `{}` | `result.smart_wash`, `result.wash_interval` | Cache and app conversion into backWashMode/washInterval; interval units not established. |
| `get_dirty_object_detect_status` | 24503 | `{}` | `result.status` | App switch dirtyDetectSwitch; setting rather than live detection. |
| `get_pet_supplies_deep_clean_status` | 24512 | `untraced` | `result.status` | Consumer populates petDeepClean and associated UI props; not a detected pet object. |
| `get_clean_follow_ground_material_status` | 24494 | `untraced` | `result.status` | App updates floorDirectionSwitch and floor direction tip. |
| `get_flow_led_status` | 24328 | `[]` | `result.status` | App updates flowLedStatusSwitch. |
| `get_ap_mic_led_status` | 24331 | `untraced` | `result.status` | App updates voiceControlLedStatus; do not infer microphone recording from LED setting. |
| `get_map_beautification_status` | 25551 | `untraced` | `result.status` | App bitwise extraction: partition 0, carpet 1, mop floor 2, liberating 3, wash path 4, ToF obstacle map 8, segment connection 11, paths 12. |
| `get_offline_map_status` | 24276 | `untraced` | `result.common_switch_status` | Bit 0 used for offline map enabled. Not evidence of privacy policy or cloud isolation. |
| `app_get_dryer_setting` | 15801 | `[]` | `result` | Raw object cached and converted to dryTime; raw fields and units still unresolved. |
| `app_get_clean_estimate_info` | 25944, 25938, 25939 | `{}` | `result.clean_estimate` | Nine fields previously documented in v0.5; dedicated page sets 5000 ms interval (25938:48–67) plus immediate retrieval. This is app-page behaviour, not recommended polling cadence. |
| `get_dock_info` | 6061 | `{}` | `result` | Consumer gated by Dock.supportGetDockInfo and cached as dockInfo; component schema untraced. |
| `get_right_brush_stretch_status` | 24500 | `{}` | `result.status` | Compares to 1; configuration not physical position. |
| `get_stretch_tag_status` | 24509 | `{}` | `result.status` | Compares to 1; configuration not physical position. |

## Capability dependencies

| Method | Function | Observed app predicate |
|---|---:|---|
| `get_dock_info` | 6061 | Dock.supportGetDockInfo |
| `get_dust_collection_mode` | 15883 | FM.isDustCollectionSettingSupported — Conditional inclusion in dock batch |
| `get_auto_delivery_cleaning_fluid` | 15883 | shouldLoadAutoDeliveryCleanFluid — Checks robot detergent support, dock fluid features and cached module/status; exact expression not simplified. |
| `get_wash_water_temperature` | 15883 | FM.isHotWashTowelSupported — Conditional inclusion in dock batch |
| `app_get_dryer_setting` | 15883 | FM.isSupportedDrying OR Dock.isCollectWashDry — Conditional inclusion in dock batch, not a universal firmware constraint. |

These describe UI or batch-selection behaviour, not firmware permission checks. Do not infer unsupported hardware from an absent result.

## Packed map settings

![Map beautification bit layout](../../diagrams/a144/map-beautification-status.svg)

![Offline map flag](../../diagrams/a144/offline-map-status.svg)

Unknown bits remain unknown. These fields describe configuration, not proof of automatic object detection or cloud isolation.

## Cleaning timeline

![Timeline response](../../diagrams/a144/clean-timeline.svg)

The app reads events and more; event IDs, payload types, pagination semantics and clock units still need tracing. Historical and live wrappers take different caller objects. No live queries performed.

## Coverage ledger

| Method | Wrapper function IDs | Search coverage | Selected trace |
|---|---|---|---|
| `app_get_arm_joints_data` | 5537 | wrapper only or other consumer | Open |
| `app_get_basic_info` | 5538 | result cooccurrence candidate | v0.5 |
| `app_get_carpet_deep_clean_status` | 5481 | result cooccurrence candidate | v0.5 |
| `app_get_clean_estimate_info` | 5475 | result cooccurrence candidate | v0.6 |
| `app_get_dryer_setting` | 5468 | result cooccurrence candidate | v0.6 |
| `app_get_init_status` | 5324 | result cooccurrence candidate | v0.5 |
| `app_get_locale` | 5303 | result cooccurrence candidate | Open |
| `app_get_program` | 5514 | result cooccurrence candidate | Open |
| `app_get_program_runtime` | 5515 | wrapper only or other consumer | Open |
| `app_get_program_soundlist` | 5516 | wrapper only or other consumer | Open |
| `app_get_programs_summary` | 5517 | result cooccurrence candidate | Open |
| `app_get_robot_setting` | 5533, 5535 | result cooccurrence candidate | v0.5 |
| `app_get_robot_setting_array` | 5534 | result cooccurrence candidate | v0.5 |
| `app_get_segment_clean_subdivision` | 5550 | result cooccurrence candidate | v0.5 |
| `app_get_status` | 5275 | result cooccurrence candidate | Open |
| `app_get_tidy_up_map` | — | no match in this sweep | Open |
| `app_get_tidy_up_zones` | 5553 | wrapper only or other consumer | Open |
| `app_get_wifi_list` | 5482 | result cooccurrence candidate | Open |
| `app_get_zoned_clean_subdivision` | 5563 | result cooccurrence candidate | v0.5 |
| `app_tidy_up_record_detail` | 5551 | result cooccurrence candidate | Open |
| `app_tidy_up_record_summary` | 5552 | result cooccurrence candidate | Open |
| `get_ap_mic_led_status` | 5560 | result cooccurrence candidate | v0.6 |
| `get_auto_delivery_cleaning_fluid` | 5488 | result cooccurrence candidate | v0.6 |
| `get_camera_status` | 5341 | result cooccurrence candidate | Open |
| `get_carpet_clean_mode` | 5388 | result cooccurrence candidate | Open |
| `get_carpet_mode` | 5298 | result cooccurrence candidate | Open |
| `get_child_lock_status` | 5386 | result cooccurrence candidate | Open |
| `get_clean_detail` | 5539 | result cooccurrence candidate | v0.6 |
| `get_clean_follow_ground_material_status` | 5425 | result cooccurrence candidate | v0.6 |
| `get_clean_motor_mode` | 5409 | wrapper only or other consumer | Open |
| `get_clean_record` | 5315, 5316 | result cooccurrence candidate | v0.5 |
| `get_clean_record_map` | — | no match in this sweep | Open |
| `get_clean_record_map_v2` | — | no match in this sweep | Open |
| `get_clean_sequence` | 5363 | result cooccurrence candidate | Open |
| `get_clean_summary` | 5314 | result cooccurrence candidate | v0.5 |
| `get_collision_avoid_status` | 5427 | result cooccurrence candidate | v0.6 |
| `get_consumable` | 5312 | result cooccurrence candidate | Open |
| `get_current_sound` | 5294 | result cooccurrence candidate | Open |
| `get_custom_mode` | 5291 | wrapper only or other consumer | Open |
| `get_customize_clean_mode` | 5336 | result cooccurrence candidate | Open |
| `get_debug_voxel_map` | 5554 | result cooccurrence candidate | v0.6 |
| `get_device_ice` | 5378 | result cooccurrence candidate | Open |
| `get_device_sdp` | 5377 | result cooccurrence candidate | Open |
| `get_dirty_object_detect_status` | 5541 | result cooccurrence candidate | v0.6 |
| `get_dnd_timer` | 5321 | result cooccurrence candidate | Open |
| `get_dock_info` | 5484 | result cooccurrence candidate | v0.6 |
| `get_dust_collection_mode` | 5431 | result cooccurrence candidate | v0.6 |
| `get_dust_collection_switch_status` | 5415 | result cooccurrence candidate | v0.6 |
| `get_dynamic_data` | 5487 | result cooccurrence candidate | v0.5 |
| `get_dynamic_map_diff` | 5486 | result cooccurrence candidate | v0.5 |
| `get_fan_motor_work_timeout` | 5421 | wrapper only or other consumer | Open |
| `get_flow_led_status` | 5429 | result cooccurrence candidate | v0.6 |
| `get_fresh_map` | — | no match in this sweep | Open |
| `get_fw_features` | 5322 | wrapper only or other consumer | v0.5 |
| `get_gap_deep_clean_status` | 5542 | result cooccurrence candidate | v0.6 |
| `get_handle_leak_water_status` | 5562 | result cooccurrence candidate | v0.6 |
| `get_homesec_connect_status` | 5381 | result cooccurrence candidate | v0.5 |
| `get_identify_furniture_status` | 5358 | result cooccurrence candidate | Open |
| `get_identify_ground_material_status` | 5355 | result cooccurrence candidate | Open |
| `get_led_status` | 5328 | result cooccurrence candidate | Open |
| `get_log_upload_status` | — | no match in this sweep | Open |
| `get_map` | — | no match in this sweep | Open |
| `get_map_beautification_status` | 5417 | result cooccurrence candidate | v0.6 |
| `get_map_status` | 5276 | wrapper only or other consumer | Open |
| `get_map_v1` | — | no match in this sweep | Open |
| `get_map_v2` | — | no match in this sweep | Open |
| `get_mop_motor_status` | 5423 | wrapper only or other consumer | Open |
| `get_mop_reverse_pwm_values` | 5492 | result cooccurrence candidate | Open |
| `get_mop_template_params_by_id` | 5452 | wrapper only or other consumer | Open |
| `get_mop_template_params_summary` | 5451 | wrapper only or other consumer | Open |
| `get_multi_dnd_timer` | 5544 | result cooccurrence candidate | Open |
| `get_multi_map` | — | no match in this sweep | Open |
| `get_multi_maps_list` | 5346 | result cooccurrence candidate | Open |
| `get_network_info` | 5313 | result cooccurrence candidate | Open |
| `get_offline_map_status` | 5491 | result cooccurrence candidate | v0.6 |
| `get_optimize_battery_status` | 5545 | result cooccurrence candidate | v0.6 |
| `get_particular_status` | 5546 | result cooccurrence candidate | v0.5 |
| `get_persist_map` | — | no match in this sweep | Open |
| `get_pet_supplies_deep_clean_status` | 5547 | result cooccurrence candidate | v0.6 |
| `get_prop` | 5275 | result cooccurrence candidate | Open |
| `get_random_pkey` | 5390 | result cooccurrence candidate | Open |
| `get_recover_map` | 5399 | wrapper only or other consumer | Open |
| `get_recover_maps` | 5403 | wrapper only or other consumer | Open |
| `get_right_brush_stretch_status` | 5549 | result cooccurrence candidate | v0.6 |
| `get_room_mapping` | 5345 | result cooccurrence candidate | Open |
| `get_rt_clean_detail` | 5548 | result cooccurrence candidate | v0.6 |
| `get_scenes_valid_tids` | 5446 | result cooccurrence candidate | Open |
| `get_segment_status` | 5278 | wrapper only or other consumer | Open |
| `get_serial_number` | 5332 | result cooccurrence candidate | Open |
| `get_server_timer` | 5304 | result cooccurrence candidate | Open |
| `get_smart_wash_params` | 5448 | result cooccurrence candidate | v0.6 |
| `get_sound_progress` | 5296 | result cooccurrence candidate | Open |
| `get_sound_volume` | 5329 | result cooccurrence candidate | Open |
| `get_status` | 5275 | result cooccurrence candidate | v0.5 |
| `get_stretch_tag_status` | 5540 | result cooccurrence candidate | v0.6 |
| `get_testid` | 5361 | result cooccurrence candidate | Open |
| `get_timer` | 5310 | result cooccurrence candidate | Open |
| `get_timer_detail` | 5344 | result cooccurrence candidate | Open |
| `get_timer_summary` | 5343 | result cooccurrence candidate | Open |
| `get_timezone` | 5299 | result cooccurrence candidate | Open |
| `get_turn_server` | 5373 | result cooccurrence candidate | Open |
| `get_type_identify_description` | 5555 | result cooccurrence candidate | v0.6 |
| `get_valley_electricity_timer` | 5465 | result cooccurrence candidate | Open |
| `get_voice_history` | 5500 | result cooccurrence candidate | Open |
| `get_voice_history_summary` | 5499 | result cooccurrence candidate | Open |
| `get_voice_service_switch` | 5502 | result cooccurrence candidate | Open |
| `get_wash_debug_params` | 5432 | wrapper only or other consumer | Open |
| `get_wash_towel_mode` | 5450 | result cooccurrence candidate | v0.6 |
| `get_wash_towel_params` | 5440 | wrapper only or other consumer | v0.5 |
| `get_wash_water_temperature` | 5561 | result cooccurrence candidate | v0.6 |
| `get_water_box_custom_mode` | 5333 | wrapper only or other consumer | Open |
| `test_get_enable_wakeup` | 5556 | wrapper only or other consumer | Open |
| `test_get_move_in_place` | 5557 | wrapper only or other consumer | Open |
| `test_get_voice_keep_seconds` | 5558 | wrapper only or other consumer | Open |
| `test_get_voice_list` | 5559 | wrapper only or other consumer | Open |
| `user.app_get_map` | — | no match in this sweep | Open |
| `user.get_carpet_mode` | 5298 | result cooccurrence candidate | Open |
| `user.get_clean_record` | 5315, 5316 | result cooccurrence candidate | Open |
| `user.get_clean_record_map` | — | no match in this sweep | Open |
| `user.get_clean_record_map_v2` | — | no match in this sweep | Open |
| `user.get_clean_summary` | 5314 | result cooccurrence candidate | Open |
| `user.get_consumable` | 5312 | result cooccurrence candidate | Open |
| `user.get_current_sound` | 5294 | result cooccurrence candidate | Open |
| `user.get_custom_mode` | 5291 | wrapper only or other consumer | Open |
| `user.get_dnd_timer` | 5321 | result cooccurrence candidate | Open |
| `user.get_log_upload_status` | — | no match in this sweep | Open |
| `user.get_map_v1` | — | no match in this sweep | Open |
| `user.get_map_v2` | — | no match in this sweep | Open |
| `user.get_prop` | 5275 | result cooccurrence candidate | Open |
| `user.get_serial_number` | 5332 | result cooccurrence candidate | Open |
| `user.get_sound_progress` | 5296 | result cooccurrence candidate | Open |
| `user.get_sound_volume` | 5329 | result cooccurrence candidate | Open |
| `user.get_timer` | 5310 | result cooccurrence candidate | Open |
| `user.get_timezone` | 5299 | result cooccurrence candidate | Open |

## Contribution checklist

Select a candidate consumer function, independently verify receiver register/data flow and the result field, then submit function ID, instruction offsets, source hash, field path, observed conversion, capability conditions and explicit unknowns. Do not upload personal data or proprietary disassembly. No automatic probing or command activation.
