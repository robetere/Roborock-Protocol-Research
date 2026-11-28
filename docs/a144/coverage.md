# Research coverage — 0.3.0

## Reproducibility

Use the plugin downloader. Hash the ZIP, index.android.bundle and readable map parser; match catalogues before citing offsets. Use a Hermes v96-compatible disassembler. Scan constant integer-object constructions, locate their assignments, then trace consumer functions to actual parsed data and model-specific capability tests. Never execute the package. The first heuristic walk reached instruction boundaries in 34,800 of 34,803 function headers, with three header cases unresolved. It found 1,615 integer literal objects and 1,212 nearby named assignments; these counts include framework/style constants. This is a search inventory, **not proof that every enum is recovered or every instruction is decoded correctly**. Forty selected domain tables are published in v0.3; v0.1/v0.2 hold earlier tables. Dynamic assignments, switches, bitwise calculations, string values and native libraries require separate passes. No proprietary disassembly published.

| Workstream | Status | What remains |
|---|---|---|
| Parser schema inventory | 59/59 named blocks indexed and illustrated | validate actual device records, header variants, signedness |
| Integer literal sweep | initial whole-bundle heuristic pass | independent decoder cross-check, 3 unresolved headers, manual candidate review |
| Capability indices | 108 named constants | trace bit packing, retrieve actual model profile, alias 89 |
| Dedicated state enum | static | reconcile namespace with home-card and raw device status |
| Dock / cleaning / carpet | static settings tables | wire field and supported-value binding, cycle-time semantics |
| Sensor status | icon mapping static | physical meaning, unknown pairs |
| Furniture / obstacles | static | percent scaling and real classification validation |
| Missed cleaning reasons | open | trace consumer switch, repeat status |
| Mop errors | open | enumerate error/suberror pairs |
| Low space / threshold | open | type bindings and units |
| Other enum forms | open | dynamic, string, switch, native modules |

## Control Station follow-up (not implemented)

Separate detected furniture, detected obstacles, manually placed furniture and sensor/hardware events layers. Native map footprint and edited flag remain distinct from manual scene geometry. Preserve stale/source indicators. No camera requirement and no command changes from static constants. Do not alter drive interlocks based on the state-name conflict.

## Contribute

See [contribution guide](../../CONTRIBUTING.md). Start with one open field or enumeration, state the model, source hash, parser line/function and offset, exact numeric mapping, expected consumer, confidence and safe reproduction. Reviewers should independently reproduce before promoting evidence. Keep unknown values in place; don't guess units.

## v0.4 consumer trace update

Generic capability hex encoding is statically resolved (function 5803); the complete predicate set and actual robot capability profile are not. Packed dss/rss/wash_status/common_status fields traced, polarity and detailed enum meanings open. Nested cleaning_info and derived-state processing identified. Drying display variable uses seconds, but raw rdt mapping unresolved. See [consumer traces](consumer-traces.md). No runtime testing in this pass.

## v0.5 RPC sweep

Central RPC module and default/alternate method tables located. 388 distinct names indexed, including 242 direct candidates; 27 selected parameter shapes traced (one is a selector rather than direct call). Remaining data flow, response schemas, safety and capability checks, dynamic/native methods and firmware acceptance are open. See [RPC dictionary](rpc-dictionary.md). No runtime requests.

## v0.6 read-consumer sweep

134 lexical read candidates indexed; 118 matched to 105 wrapper names, 95 have result co-occurrence hints. 26 selected response consumers inspected, five UI/batch gates traced. Remaining candidates need register/data-flow review; name matching is not a call graph. Three unresolved function headers remain. See [read consumers](read-consumers.md). No runtime testing.

## v0.7 timeline and map consumers

19 selected event display branches (including unresolved helper meanings), keyed and packed cleaning settings, dynamic-map difference and data consumer traces, preliminary particular-status bitset construction. Source hashes rechecked. Full payload dictionary, timestamp units, difference discriminator semantics, complete selector ordering and dock/estimate scaling remain open. See [timeline and dynamic map](timeline-dynamic-map.md).

## v0.8 six-area follow-up

69-entry selective-status ordering recovered; chunk mask/shift constants still open. Additional wash submode lookup (not proven timeline IDs), dynamic diff object fields and dock display exceptions documented. Estimate display area/time units traced. 91 APK native libraries inventoried, six ELF metadata records, zero .so in a144 plugin. Native function bodies not audited. See [static follow-up](static-followup.md).

## v0.9 correction

All three previously unresolved headers are now resolved using the corrected extended-header offset extraction. All 34,803 a144 function boundaries reached, 1,238,750 instruction boundaries, 158 observed opcodes. 192 operand definitions match pinned hermes-dec reference, no extra 192–205 opcodes observed. Candidate counts unchanged. Full independent decoder execution, control-flow validation and enumeration dispositions remain open. See [bytecode audit](bytecode-audit.md).

## v0.10 enumeration inventory

2,438 literal candidates indexed locally using the published scanner: 1,615 integer and 823 string objects. 16 immediate-switch sites. 17 additional named tables published. Layout/animation buckets are heuristics, not final exclusions. Dynamic assignments, mixed-value objects, branch target analysis and manual dispositions remain outstanding. See [enumeration inventory](enum-inventory.md).

## v0.10.1 expanded inventory

9,820 object candidates, 2,934 buffered arrays and 18,139 adjacent literal/write pairs (overlapping site categories). All 16 immediate-switch tables structurally validated (391 entries plus defaults). Ten additional literal tables documented. Per-candidate dispositions, switch semantics, full control flow and independent reproduction remain open. See [extended inventory](enum-extended.md).

## v0.10.2 flow and grouping

Original bundle rechecked. 84,599 relative branch sites and 34,802 closure references audited; no invalid targets reported by normal-flow approximation. 174,556 basic-block candidates. Exception edges and full generator semantics remain unmodeled. 9,820 object sites grouped into 7,121 ordered or 7,010 unordered content groups, no source sites excluded. Eight more app tables. See [flow and grouping](flow-groups.md).

## v0.10.3 exception and constant audit

All 2,062 exception-handler records validate, including Catch target instruction. Conservative exception graph reaches 18,487 additional instructions; 6,938 remain unreached by the approximation, not proven dead. Local constant tracking found 17,360 candidate writes including 670 nonadjacent origins and 19 multi-write groups preliminarily reviewed. Generator, cross-block tracking, broader candidate and module review remain open. See [exception audit](exception-audit.md).

## v0.11 interface-focused update

Verified source hashes and traced raw rdt to drying countdown seconds; wash_interval conversion and status fields; get_basic_switch_info and get_basic_carpet_info as batch selectors; full 32-bit carpet field layout, switch bits, 64-bit selective-status chunk encoding. Worker dynamic validator and six explicit length-check guards documented, with stricter offline validator including nonceData. APK map-bridge names located in classes4.dex, semantics open. See [interface findings](interface-focused.md). Physical support and safe merge semantics remain unverified.
