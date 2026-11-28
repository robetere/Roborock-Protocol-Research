# a144 RPC dictionary — v0.5.0

[Machine-readable dictionary](../../catalogues/a144-rpc-v0.5.json). Static analysis of product 146 plugin; input hash in JSON. The app includes shared multi-model code. No method is hardware-verified by this pass. Classifications below are name-based research candidates, not permission to call.

## Coverage

342 exported closures in function 5259; 336 have literal or symbol candidates using the dispatch environment slot. Two method tables in function 8615 (102 default, 57 alternate); 242 distinct direct method-name candidates with 250 references after removing two obvious parameter keys. 388 distinct dictionary names across both tables and direct candidates, including aliases. The 519-string broad scan also contains unrelated UI and analytics labels; do not count them as RPCs.

## Method resolution

![Method resolution](../../diagrams/a144/rpc-resolution.svg)

The shared wrapper function 5267 selects app transport paths with model/spec/retry predicates; 5263 constructs id/method/params before the spec path. This is a static call-chain summary, not transport implementation guidance. Function 8615 selects one of two naming tables using product/model conditions. Keep names in their original namespaces; do not normalise user-prefixed methods silently.

## Selected wrapper and response traces

`[]`, `{}`, and argument-dependent params are intentionally distinct. Argument placeholders are descriptive, not executable examples. Units and server-side validation are not yet established.

| Method | App wrapper function | App parameter shape | Response path | Evidence / limitation |
|---|---:|---|---|---|
| `app_get_init_status` | 5324 | `[]` | result[0] | sw_version,local_info,new_feature_info_str and related initial status fields; see v0.4 (consumer 171) |
| `get_fw_features` | 5322 | `[]` | Untraced | Wrapper only |
| `get_clean_summary` | 5314 | `[]` | Untraced | Wrapper only |
| `get_clean_record` | 5315 | `[argument1]` | Untraced | Wrapper only |
| `get_status` | 5275 | `[Methods.GetStatus] (sent through Methods.GetProp)` | Untraced | Important: this wrapper actually calls get_prop with a get_status selector, not standalone get_status. |
| `app_get_clean_estimate_info` | 5475 | `{}` | result.clean_estimate | total_area,remaining_area,total_battery,remaining_battery,total_time,remaining_time,percent,clean_time_rate,battery_consumption_rate (consumer 25944) |
| `get_dock_info` | 5484 | `{}` | result | Cached as dockInfo; gated by Dock.supportGetDockInfo; exact subfields not yet traced. (consumer 6061) |
| `app_get_dryer_setting` | 5468 | `[]` | result | dryerSetConvert consumer; exact raw fields not established. (consumer 15801) |
| `get_dynamic_map_diff` | 5486 | `argument1 unchanged` | Untraced | Wrapper only |
| `get_dynamic_data` | 5487 | `argument1 unchanged` | Untraced | Wrapper only |
| `get_particular_status` | 5546 | `{data: argument1}` | result | Specific data selectors require further tracing. (consumer 8458) |
| `app_get_basic_info` | 5538 | `argument1 unchanged` | result | Batch response contains per-method keys including get_dock_info and get_timezone. (consumer 6052) |
| `app_get_robot_setting` | 5533 | `{name: argument1}` | Untraced | Alternate wrapper 5535 maps names to an array of objects with name keys (5536). |
| `app_get_robot_setting_array` | 5534 | `{name: argument1}` | Untraced | Wrapper only |
| `get_dust_collection_mode` | 5431 | `[]` | Untraced | Wrapper only |
| `get_wash_towel_params` | 5440 | `[]` | Untraced | Wrapper only |
| `get_wash_towel_mode` | 5450 | `{}` | result | Consumer references wash_mode; exact full shape untraced. (consumer 15778) |
| `get_wash_water_temperature` | 5561 | `{}` | result | Wrapper only (consumer 15782) |
| `get_right_brush_stretch_status` | 5549 | `{}` | result.status | UI maps equality to 1 to rightBrushStretch. This is a setting, not proof of actual actuator position. (consumer 24500) |
| `get_stretch_tag_status` | 5540 | `{}` | result.status | UI compares to 1; not proof of physical extension. (consumer 24509) |
| `get_dirty_object_detect_status` | 5541 | `{}` | Untraced | Wrapper only |
| `app_get_segment_clean_subdivision` | 5550 | `argument1 unchanged` | Untraced | Wrapper only |
| `app_get_zoned_clean_subdivision` | 5563 | `argument1 unchanged` | Untraced | Wrapper only |
| `get_smart_wash_params` | 5448 | `{}` | Untraced | Wrapper only |
| `get_flow_led_status` | 5429 | `[]` | Untraced | Wrapper only |
| `app_get_carpet_deep_clean_status` | 5481 | `{}` | Untraced | Wrapper only |
| `get_homesec_connect_status` | 5381 | `[]` | Untraced | Wrapper only |

## Cleaning estimate

![Cleaning estimate fields](../../diagrams/a144/clean-estimate.svg)

Function 25944 reads nine fields from result.clean_estimate. This provides a promising future HUD data source, but units, update cadence, availability and response validity are unverified. No runtime requests made.

## Complete static name index

Search this page or the JSON for a method. 'R' means read candidate by name; 'W' means write/action candidate by name; '?' means unclassified. None are an allowlist. Direct references are function:instruction offset, table-only references use function 8615. Do not run exploratory actuator, safety, camera, privacy, debug, network or destructive operations.

| Method | Class | Default symbol | Alternate symbol | Direct refs |
|---|---|---|---|---|
| `add_mop_template_params` | ? | — | — | 5453:9 |
| `app_amethyst_drain_all_water` | ? | — | — | 5478:9 |
| `app_amethyst_self_check` | ? | — | — | 5477:9 |
| `app_arm_direction_move` | ? | — | — | 5504:19 |
| `app_arm_in_compartment` | ? | — | — | 5565:9 |
| `app_arm_move` | ? | — | — | 5505:41, 5570:55 |
| `app_arm_out_compartment` | ? | — | — | 5567:9 |
| `app_arm_recover` | ? | — | — | 5506:17 |
| `app_backup_file_to_server` | ? | — | — | 5507:62 |
| `app_change_camera` | ? | — | — | 5508:19 |
| `app_charge` | W | AppCharge | — | — |
| `app_copy_program` | ? | — | — | 5509:81 |
| `app_del_server_backup_file` | ? | — | — | 5510:62 |
| `app_delete_program` | W | — | — | 5511:73 |
| `app_delete_tidy_up_record` | W | DelTidyUpRecord | — | — |
| `app_delete_wifi` | W | — | — | 5483:18 |
| `app_empty_inbuilt_water_tank` | ? | — | — | 5479:9 |
| `app_empty_rinse_tank_water` | ? | — | — | 5613:9 |
| `app_exhibition_action` | ? | — | — | 5512:25 |
| `app_exhibition_enter_exit` | ? | — | — | 5513:19 |
| `app_get_arm_joints_data` | R | — | — | 5537:9 |
| `app_get_basic_info` | R | — | — | 5538:9 |
| `app_get_carpet_deep_clean_status` | R | — | — | 5481:9 |
| `app_get_clean_estimate_info` | R | — | — | 5475:9 |
| `app_get_dryer_setting` | R | — | — | 5468:9 |
| `app_get_init_status` | R | GetInitStatus | — | — |
| `app_get_locale` | R | GetRobotLocale | — | — |
| `app_get_program` | R | — | — | 5514:73 |
| `app_get_program_runtime` | R | — | — | 5515:9 |
| `app_get_program_soundlist` | R | — | — | 5516:9 |
| `app_get_programs_summary` | R | — | — | 5517:31 |
| `app_get_robot_setting` | R | — | — | 5533:18, 5535:29 |
| `app_get_robot_setting_array` | R | — | — | 5534:18 |
| `app_get_segment_clean_subdivision` | R | — | — | 5550:9 |
| `app_get_status` | R | — | GetStatus | — |
| `app_get_tidy_up_map` | R | GetTidyUpRecordMap | — | — |
| `app_get_tidy_up_zones` | R | — | — | 5553:9 |
| `app_get_wifi_list` | R | — | — | 5482:9 |
| `app_get_zoned_clean_subdivision` | R | — | — | 5563:9 |
| `app_goto_target` | W | GotoTarget | — | 5383:9 |
| `app_grip` | ? | — | — | 5566:9 |
| `app_ignore_dirty_objects` | ? | — | — | 5576:9 |
| `app_keep_alive` | ? | — | — | 5591:55 |
| `app_keep_easter_egg` | ? | — | — | 5462:9 |
| `app_migration_server_backup_file` | ? | — | — | 5519:42 |
| `app_modify_program` | ? | — | — | 5520:81 |
| `app_omission_area_replenish` | ? | — | — | 5618:9 |
| `app_open_gripper` | ? | — | — | 5522:9 |
| `app_pause` | W | AppPause | — | — |
| `app_pick_up` | ? | — | — | 5568:19 |
| `app_pick_up_enter_exit` | ? | — | — | 5564:19 |
| `app_program_enter_exit` | ? | — | — | 5523:73 |
| `app_put_down` | ? | — | — | 5569:19 |
| `app_rc_end` | W | AppRemoteControlEnd | — | — |
| `app_rc_lds_lifting` | W | — | — | 5518:19 |
| `app_rc_mop` | W | — | — | 5521:19 |
| `app_rc_move` | W | AppRemoteControlMove | — | — |
| `app_rc_roller_mop` | W | — | — | 5526:19 |
| `app_rc_roller_mop_cover` | W | — | — | 5525:19 |
| `app_rc_start` | W | AppRemoteControlStart | — | — |
| `app_rc_stop` | W | — | — | 5370:9 |
| `app_recover_server_backup_file` | ? | — | — | 5524:62 |
| `app_resolve_prompt` | ? | — | — | 5572:19 |
| `app_resume` | ? | — | — | 5573:9 |
| `app_resume_build_map` | W | — | — | 5340:9 |
| `app_resume_patrol` | W | — | — | 5574:9 |
| `app_resume_zoned_clean` | W | ResumeZonedClean | — | — |
| `app_save_beautification_pic` | ? | — | — | 5598:9 |
| `app_save_program` | ? | — | — | 5527:66 |
| `app_segment_clean` | ? | SegmentClean | SegmentClean | — |
| `app_segment_clean_subdivision` | ? | — | — | 5580:9 |
| `app_set_beautify_blocks` | W | — | — | 5577:9 |
| `app_set_carpet_deep_clean_status` | W | — | — | 5480:9 |
| `app_set_clean_mop_power` | W | — | — | 5592:19 |
| `app_set_clean_mop_type` | W | — | — | 5593:19 |
| `app_set_clean_sequence_type` | W | — | — | 5585:203 |
| `app_set_cross_carpet_cleaning_status` | W | — | — | 5583:18 |
| `app_set_curtains` | W | — | — | 5575:9 |
| `app_set_dirty_replenish_clean_status` | W | — | — | 5588:9 |
| `app_set_door_sill_blocks` | W | — | — | 5350:9 |
| `app_set_dryer_setting` | W | — | — | 5469:80 |
| `app_set_dryer_status` | W | — | — | 5470:18 |
| `app_set_dynamic_config` | W | — | — | 5473:35 |
| `app_set_ignore_stuck_point` | W | — | — | 5359:9 |
| `app_set_low_space_zones` | W | — | — | 5578:9 |
| `app_set_priority_carpet_cleaning_status` | W | — | — | 5495:18 |
| `app_set_robot_setting` | W | — | — | 5581:25 |
| `app_set_robot_setting_array` | W | — | — | 5582:25 |
| `app_set_smart_cliff_forbidden` | W | — | — | 5360:9 |
| `app_set_smart_door_sill` | W | — | — | 5351:9 |
| `app_set_tidy_up_zones` | W | — | — | 5599:9 |
| `app_skip_current_cleaning_area` | ? | — | — | 5496:9 |
| `app_spot` | W | AppSpot | — | — |
| `app_start` | W | AppStart | — | — |
| `app_start_build_map` | W | — | — | 5339:9 |
| `app_start_collect_dust` | W | — | — | 5405:9 |
| `app_start_easter_egg` | W | — | — | 5461:9 |
| `app_start_object_patrol` | W | — | — | 5610:9 |
| `app_start_patrol` | W | — | — | 5611:27 |
| `app_start_pet_patrol` | W | — | — | 5612:9 |
| `app_start_program` | W | — | — | 5528:66 |
| `app_start_replenish_clean_area` | W | — | — | 5497:9 |
| `app_start_tidy_up` | W | — | — | 5614:19 |
| `app_start_wash` | W | — | — | 5410:9 |
| `app_stop` | W | AppStop | — | — |
| `app_stop_collect_dust` | W | — | — | 5406:9 |
| `app_stop_grasp` | W | — | — | 5529:9 |
| `app_stop_wash` | W | — | — | 5411:9 |
| `app_switch_dock_cool_fan` | ? | — | — | 5589:18 |
| `app_tidy_up_record_detail` | R | GetTidyUpRecord | — | — |
| `app_tidy_up_record_summary` | R | GetTidyUpSummary | — | — |
| `app_update_unsave_map` | ? | — | — | 5467:19 |
| `app_wakeup_robot` | ? | AppWakeupRobot | — | — |
| `app_zoned_clean` | ? | StartZonedClean | — | — |
| `app_zoned_clean_subdivision` | ? | — | — | 5617:9 |
| `change_sound_volume` | W | SetSoundVolume | — | — |
| `check_homesec_password` | ? | — | — | 5382:19 |
| `climbing_to_designated_floor` | ? | — | — | 5530:19 |
| `close_dnd_timer` | ? | CloseDndTimer | — | — |
| `close_valley_electricity_timer` | ? | — | — | 5466:9 |
| `del_clean_record` | W | DelCleanRecord | — | — |
| `del_map` | W | DeleteSelectMap | — | — |
| `del_mop_template_params` | W | — | — | 5455:18 |
| `del_server_timer` | W | DeleteServerTimer | DeleteServerTimer | — |
| `del_timer` | W | DelTimer | — | — |
| `delete_all_voice_history` | W | — | — | 5501:9 |
| `dnld_install_sound` | ? | SetSoundPackage | — | — |
| `enable_homesec_voice` | W | — | — | 5442:19 |
| `enable_log_upload` | W | EnableLogUpload | — | — |
| `end_edit_map` | ? | EndEditMap | — | — |
| `find_me` | ? | FindMe | — | — |
| `get_ap_mic_led_status` | R | — | — | 5560:9 |
| `get_auto_delivery_cleaning_fluid` | R | — | — | 5488:9 |
| `get_camera_status` | R | — | — | 5341:9 |
| `get_carpet_clean_mode` | R | — | — | 5388:9 |
| `get_carpet_mode` | R | GetCarpetMode | — | — |
| `get_child_lock_status` | R | — | — | 5386:9 |
| `get_clean_detail` | R | — | — | 5539:9 |
| `get_clean_follow_ground_material_status` | R | — | — | 5425:9 |
| `get_clean_motor_mode` | R | — | — | 5409:9 |
| `get_clean_record` | R | GetCleanRecord | — | — |
| `get_clean_record_map` | R | GetCleanRecordMap | — | — |
| `get_clean_record_map_v2` | R | GetCleanRecordMapV2 | — | — |
| `get_clean_sequence` | R | — | — | 5363:9 |
| `get_clean_summary` | R | GetCleanSummary | — | — |
| `get_collision_avoid_status` | R | — | — | 5427:9 |
| `get_consumable` | R | GetSupplies | — | — |
| `get_current_sound` | R | GetCurrentSoundPackage | — | — |
| `get_custom_mode` | R | GetCustomMode | — | — |
| `get_customize_clean_mode` | R | GetCustomCleanMode | — | — |
| `get_debug_voxel_map` | R | — | — | 5554:9 |
| `get_device_ice` | R | — | — | 5378:9 |
| `get_device_sdp` | R | — | — | 5377:9 |
| `get_dirty_object_detect_status` | R | — | — | 5541:9 |
| `get_dnd_timer` | R | GetDndTimer | — | — |
| `get_dock_info` | R | — | — | 5484:9 |
| `get_dust_collection_mode` | R | — | — | 5431:9 |
| `get_dust_collection_switch_status` | R | — | — | 5415:9 |
| `get_dynamic_data` | R | — | — | 5487:9 |
| `get_dynamic_map_diff` | R | — | — | 5486:9 |
| `get_fan_motor_work_timeout` | R | — | — | 5421:9 |
| `get_flow_led_status` | R | — | — | 5429:9 |
| `get_fresh_map` | R | GetFreshMap | — | — |
| `get_fw_features` | R | GetFWFeatures | — | — |
| `get_gap_deep_clean_status` | R | — | — | 5542:9 |
| `get_handle_leak_water_status` | R | — | — | 5562:9 |
| `get_homesec_connect_status` | R | — | — | 5381:9 |
| `get_identify_furniture_status` | R | — | — | 5358:9 |
| `get_identify_ground_material_status` | R | — | — | 5355:9 |
| `get_led_status` | R | GetLedStatus | — | — |
| `get_log_upload_status` | R | GetLogUploadStatus | — | — |
| `get_map` | R | GetMap | — | — |
| `get_map_beautification_status` | R | — | — | 5417:9 |
| `get_map_status` | R | GetMapStatus | — | — |
| `get_map_v1` | R | GetMapAndroid | — | — |
| `get_map_v2` | R | GetMapV2 | — | — |
| `get_mop_motor_status` | R | — | — | 5423:9 |
| `get_mop_reverse_pwm_values` | R | — | — | 5492:9 |
| `get_mop_template_params_by_id` | R | — | — | 5452:18 |
| `get_mop_template_params_summary` | R | — | — | 5451:9 |
| `get_multi_dnd_timer` | R | GetMultiDndTimer | GetMultiDndTimer | — |
| `get_multi_map` | R | GetMultiMap | — | — |
| `get_multi_maps_list` | R | GetMultiMapsList | — | — |
| `get_network_info` | R | GetNetworkInfo | — | — |
| `get_offline_map_status` | R | — | — | 5491:9 |
| `get_optimize_battery_status` | R | — | — | 5545:9 |
| `get_particular_status` | R | — | — | 5546:18 |
| `get_persist_map` | R | GetPersistMap | — | — |
| `get_pet_supplies_deep_clean_status` | R | — | — | 5547:9 |
| `get_prop` | R | GetProp | — | — |
| `get_random_pkey` | R | — | — | 5390:9 |
| `get_recover_map` | R | GetRecoverMap | — | — |
| `get_recover_maps` | R | GetRecoverMaps | — | — |
| `get_right_brush_stretch_status` | R | — | — | 5549:9 |
| `get_room_mapping` | R | GetRoomMapping | — | — |
| `get_rt_clean_detail` | R | — | — | 5548:9 |
| `get_scenes_valid_tids` | R | — | — | 5446:9 |
| `get_segment_status` | R | GetSegmentStatus | — | — |
| `get_serial_number` | R | GetSerialNumber | — | — |
| `get_server_timer` | R | GetServerTimer | GetServerTimer | — |
| `get_smart_wash_params` | R | — | — | 5448:9 |
| `get_sound_progress` | R | GetSoundPackageProgress | — | — |
| `get_sound_volume` | R | GetSoundVolume | — | — |
| `get_status` | R | GetStatus | — | — |
| `get_stretch_tag_status` | R | — | — | 5540:9 |
| `get_testid` | R | — | — | 5361:9 |
| `get_timer` | R | GetTimer | — | — |
| `get_timer_detail` | R | — | — | 5344:20 |
| `get_timer_summary` | R | — | — | 5343:9 |
| `get_timezone` | R | GetTimezone | — | — |
| `get_turn_server` | R | — | — | 5373:9 |
| `get_type_identify_description` | R | — | — | 5555:9 |
| `get_valley_electricity_timer` | R | — | — | 5465:9 |
| `get_voice_history` | R | — | — | 5500:27 |
| `get_voice_history_summary` | R | — | — | 5499:9 |
| `get_voice_service_switch` | R | — | — | 5502:9 |
| `get_wash_debug_params` | R | — | — | 5432:9 |
| `get_wash_towel_mode` | R | — | — | 5450:9 |
| `get_wash_towel_params` | R | — | — | 5440:9 |
| `get_wash_water_temperature` | R | — | — | 5561:9 |
| `get_water_box_custom_mode` | R | GetWaterBoxMode | — | — |
| `load_multi_map` | ? | LoadMultiMap | — | — |
| `manual_bak_map` | ? | — | — | 5471:19 |
| `manual_segment_map` | ? | ManualSegmentMap | — | — |
| `merge_segment` | ? | MergeSegment | — | — |
| `name_multi_map` | ? | NameMultiMap | — | — |
| `name_segment` | ? | NameSegment | — | — |
| `play_audio` | ? | — | — | 5389:9 |
| `recover_map` | ? | RecoverMap | — | — |
| `recover_multi_map` | ? | RecoverMultiMap | — | 5472:19 |
| `reset_consumable` | W | ResetSupplies | — | — |
| `reset_homesec_password` | W | — | — | 5380:9 |
| `reset_map` | W | ResetMap | — | 5402:9 |
| `resolve_error` | ? | — | — | 5441:19 |
| `resume_segment_clean` | ? | ResumeSegmentClean | ResumeSegmentClean | — |
| `reunion_scenes` | ? | — | — | 5443:18 |
| `save_furnitures` | W | — | — | 5356:9 |
| `save_map` | W | SaveMap | — | 5347:9 |
| `save_map_remind` | W | — | — | 5579:27 |
| `send_ice_to_robot` | ? | — | — | 5375:19 |
| `set_airdry_hours` | W | — | — | 5413:19 |
| `set_ap_mic_led_status` | W | — | — | 5606:9 |
| `set_app_timezone` | W | SetAppTimezone | — | — |
| `set_auto_delivery_cleaning_fluid` | W | — | — | 5489:18 |
| `set_camera_status` | W | — | — | 5342:20 |
| `set_carpet_area` | W | — | — | 5352:9 |
| `set_carpet_clean_mode` | W | — | — | 5387:19 |
| `set_carpet_mode` | W | SetCarpetMode | — | — |
| `set_ces_action` | W | — | — | 5494:9 |
| `set_child_lock_status` | W | — | — | 5385:19 |
| `set_clean_follow_ground_material_status` | W | — | — | 5424:18 |
| `set_clean_motor_mode` | W | — | — | 5293:35, 5407:182 |
| `set_clean_repeat_times` | W | — | — | 5584:19 |
| `set_clean_sequence` | W | — | — | 5362:9 |
| `set_collision_avoid_status` | W | — | — | 5426:18 |
| `set_corner_clean_mode` | W | — | — | 5498:26 |
| `set_custom_mode` | W | SetCustomMode | — | — |
| `set_customize_clean_mode` | W | SetCustomCleanMode | — | — |
| `set_debug_voxel_map` | W | — | — | 5600:18 |
| `set_dirty_object_detect_status` | W | — | — | 5587:9 |
| `set_dnd_timer` | W | SetDndTimer | — | — |
| `set_dnd_timer_actions` | W | — | — | 5476:9 |
| `set_dust_collection_mode` | W | — | — | 5430:18 |
| `set_dust_collection_switch_status` | W | — | — | 5414:18 |
| `set_fan_motor_work_timeout` | W | — | — | 5420:19 |
| `set_fds_endpoint` | W | SetFdsEndpoint | — | — |
| `set_flow_led_status` | W | — | — | 5428:18 |
| `set_gap_deep_clean_status` | W | — | — | 5590:9 |
| `set_handle_leak_water_status` | W | — | — | 5608:9 |
| `set_homesec_password` | W | — | — | 5379:9 |
| `set_identify_furniture_status` | W | — | — | 5357:9 |
| `set_identify_ground_material_status` | W | — | — | 5354:9 |
| `set_ignore_carpet_zone` | W | — | — | 5349:9 |
| `set_ignore_identify_area` | W | — | — | 5397:9 |
| `set_lab_status` | W | SetLabStatus | — | — |
| `set_led_status` | W | SetLedStatus | — | — |
| `set_map_beautification_status` | W | — | — | 5416:18 |
| `set_mop_mode` | W | — | — | 5408:20 |
| `set_mop_motor_status` | W | — | — | 5422:18 |
| `set_mop_reverse_pwm_values` | W | — | — | 5493:9 |
| `set_mop_template_id` | W | — | — | 5457:19 |
| `set_multi_dnd_timer` | W | SetMultiDndTimer | SetMultiDndTimer | — |
| `set_offline_map_status` | W | — | — | 5490:26 |
| `set_optimize_battery_status` | W | — | — | 5595:18 |
| `set_pet_supplies_deep_clean_status` | W | — | — | 5596:9 |
| `set_right_brush_stretch_status` | W | — | — | 5597:9 |
| `set_scenes_segments` | W | — | — | 5444:18 |
| `set_scenes_zones` | W | — | — | 5445:18 |
| `set_segment_ground_material` | W | — | — | 5353:9 |
| `set_server_timer` | W | SetServerTimer | SetServerTimer | — |
| `set_smart_wash_params` | W | — | — | 5447:27 |
| `set_stretch_tag_status` | W | — | — | 5586:9 |
| `set_switch_map_mode` | W | SetSwitchMapMode | — | — |
| `set_timer` | W | SetTimer | — | — |
| `set_timezone` | W | SetTimezone | — | — |
| `set_user_privacy` | W | — | — | 5601:9 |
| `set_valley_electricity_timer` | W | — | — | 5464:41 |
| `set_voice_chat_volume` | W | — | — | 5474:19 |
| `set_voice_service_switch` | W | — | — | 5503:18 |
| `set_wash_debug_params` | W | — | — | 5433:19, 5434:19, 5435:19, 5436:19 |
| `set_wash_towel_mode` | W | — | — | 5449:19 |
| `set_wash_towel_params` | W | — | — | 5437:18, 5438:18, 5439:19 |
| `set_wash_water_temperature` | W | — | — | 5607:19 |
| `set_water_box_custom_mode` | W | SetWaterBoxMode | — | — |
| `set_water_box_distance_off` | W | — | — | 5458:19 |
| `sort_mop_template_params` | ? | — | — | 5456:9 |
| `split_segment` | ? | SplitSegment | — | — |
| `start_camera_preview` | W | — | — | 5371:9 |
| `start_clean` | W | TimerStart | — | — |
| `start_edit_map` | W | StartEditMap | — | — |
| `start_new_easter_egg` | W | — | — | 5609:17 |
| `start_voice_chat` | W | — | — | 5459:9 |
| `start_wash_then_charge` | W | — | — | 5288:9 |
| `stop_camera_preview` | W | — | — | 5372:9 |
| `stop_fan_motor_work` | W | — | — | 5412:9 |
| `stop_goto_target` | W | GotoTargetStop | — | — |
| `stop_segment_clean` | W | StopSegmentClean | StopSegmentClean | — |
| `stop_voice_chat` | W | — | — | 5460:69 |
| `stop_zoned_clean` | W | StopZonedClean | — | — |
| `switch_video_quality` | W | — | — | 5376:19 |
| `switch_water_mark` | W | — | — | 5463:19 |
| `sync_rooms_info` | ? | — | — | 5615:9 |
| `test_get_enable_wakeup` | R | — | — | 5556:9 |
| `test_get_move_in_place` | R | — | — | 5557:9 |
| `test_get_voice_keep_seconds` | R | — | — | 5558:9 |
| `test_get_voice_list` | R | — | — | 5559:9 |
| `test_set_enable_wakeup` | ? | — | — | 5602:19 |
| `test_set_move_in_place` | ? | — | — | 5603:19 |
| `test_set_voice_keep_seconds` | ? | — | — | 5604:19 |
| `test_sound_volume` | ? | TestSoundVolume | — | — |
| `test_voice_speaking` | ? | — | — | 5605:25 |
| `upd_server_timer` | W | UpdateServerTimer | UpdateServerTimer | — |
| `upd_timer` | W | UpdTimer | — | — |
| `update_dock` | W | — | — | 5485:9 |
| `update_mop_template_params` | W | — | — | 5454:9 |
| `update_type_identify_description` | W | — | — | 5616:9 |
| `upload_data_for_debug_mode` | ? | — | — | 5419:9 |
| `upload_photo` | ? | — | — | 5404:9 |
| `use_new_map` | ? | UseNewMap | — | — |
| `use_old_map` | ? | UseOldMap | — | — |
| `user.app_get_map` | R | — | GetMap | — |
| `user.app_goto_target` | W | — | GotoTarget | — |
| `user.app_home` | W | — | AppCharge | — |
| `user.app_pause` | W | — | AppPause | — |
| `user.app_rc_end` | W | — | AppRemoteControlEnd | — |
| `user.app_rc_move` | W | — | AppRemoteControlMove | — |
| `user.app_rc_start` | W | — | AppRemoteControlStart | — |
| `user.app_resume_zoned_clean` | W | — | ResumeZonedClean | — |
| `user.app_spot` | W | — | AppSpot | — |
| `user.app_start` | W | — | AppStart | — |
| `user.app_wakeup_robot` | ? | — | AppWakeupRobot | — |
| `user.app_zoned_clean` | ? | — | StartZonedClean | — |
| `user.change_sound_volume` | W | — | SetSoundVolume | — |
| `user.close_dnd_timer` | ? | — | CloseDndTimer | — |
| `user.del_timer` | W | — | DelTimer | — |
| `user.dnld_install_sound` | ? | — | SetSoundPackage | — |
| `user.enable_log_upload` | W | — | EnableLogUpload | — |
| `user.find_me` | ? | — | FindMe | — |
| `user.get_carpet_mode` | R | — | GetCarpetMode | — |
| `user.get_clean_record` | R | — | GetCleanRecord | — |
| `user.get_clean_record_map` | R | — | GetCleanRecordMap | — |
| `user.get_clean_record_map_v2` | R | — | GetCleanRecordMapV2 | — |
| `user.get_clean_summary` | R | — | GetCleanSummary | — |
| `user.get_consumable` | R | — | GetSupplies | — |
| `user.get_current_sound` | R | — | GetCurrentSoundPackage | — |
| `user.get_custom_mode` | R | — | GetCustomMode | — |
| `user.get_dnd_timer` | R | — | GetDndTimer | — |
| `user.get_log_upload_status` | R | — | GetLogUploadStatus | — |
| `user.get_map_v1` | R | — | GetMapAndroid | — |
| `user.get_map_v2` | R | — | GetMapV2 | — |
| `user.get_prop` | R | — | GetProp | — |
| `user.get_serial_number` | R | — | GetSerialNumber | — |
| `user.get_sound_progress` | R | — | GetSoundPackageProgress | — |
| `user.get_sound_volume` | R | — | GetSoundVolume | — |
| `user.get_timer` | R | — | GetTimer | — |
| `user.get_timezone` | R | — | GetTimezone | — |
| `user.reset_consumable` | W | — | ResetSupplies | — |
| `user.set_carpet_mode` | W | — | SetCarpetMode | — |
| `user.set_custom_mode` | W | — | SetCustomMode | — |
| `user.set_dnd_timer` | W | — | SetDndTimer | — |
| `user.set_timer` | W | — | SetTimer | — |
| `user.set_timezone` | W | — | SetTimezone | — |
| `user.start_clean` | W | — | TimerStart | — |
| `user.stop_goto_target` | W | — | GotoTargetStop | — |
| `user.stop_zoned_clean` | W | — | StopZonedClean | — |
| `user.test_sound_volume` | ? | — | TestSoundVolume | — |
| `user.upd_timer` | W | — | UpdTimer | — |
| `user_upload_log` | ? | UserUploadLog | — | — |

## Contribute

Use the finding issue template; give the exact bundle hash, method namespace, wrapper offset, parameter data flow, response consumer and evidence level. Preserve unknowns; do not include device IDs, tokens, maps, camera material or raw proprietary code. See [coverage](coverage.md).
