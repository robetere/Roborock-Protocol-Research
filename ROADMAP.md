# Research roadmap

Priority: exhaust high-value robot-facing interfaces in APK 4.76.08 and a144 product 146 plugin before dynamic analysis or discovery LAB. Historical progress: [through v0.8](docs/history/roadmap-through-v0.8.md). No robot requests, official app execution, camera activation, configuration changes during Phase A.

## Phase A — Static (active)

| Milestone | Deliverable |
|---|---|
| 0.9 | Resolve function headers, independently cross-check decoder, reproducible scan inventory |
| 0.10 | Supporting bytecode/enum tools; continue only for robot-interface questions |
| 0.11 | Disposition all RPC names, wrappers, params, responses and capability checks |
| 0.12 | Complete telemetry, errors, selectors, timers and timeline payloads |
| 0.13 | Audit all map blocks, variants, units and dynamic patches |
| 0.14 | Hardware control interfaces, capability and safety conditions |
| 0.15 | Camera, video and network interfaces; relevant DEX/JS/JNI bridges |
| 0.16 | Relevant native communication and map-processing implementations |
| 0.17 | Interface security/privacy audit and cross-source reconciliation |
| 0.18 | Static acceptance report and runtime-only hypothesis register |

Milestone numbers are planning labels, not fixed release promises.

## Static acceptance gate

- [ ] Every scoped artifact hashed and inventoried; first-party modules and relevant bridge boundaries reviewed or explicitly blocked.
- [ ] Reproducible scan and independent decoder comparison; all remaining discrepancies explained.
- [ ] Every relevant robot-interface enum, RPC, map and native candidate disposition recorded, including newly identified ones.
- [ ] Raw vs display values, aliases, parameters, response fields, units and capabilities evidenced or explicitly unknown.
- [ ] Original bit/byte diagrams for binary layouts and schema diagrams for JSON; no invented offsets.
- [ ] Synthetic regression tests for bounded offline decoders; passing CI is not hardware evidence.
- [ ] Static leads exhausted, blockers bounded with failed approaches recorded; runtime-only questions explicitly distinguished.
- [ ] Publish acceptance report and obtain agreement before Phase B.

Generic UI/framework internals are outside scope unless needed for an interface trace. Do not claim universal protocol completeness. See [workflow](docs/research-workflow.md).

## Phase B — Dynamic analysis (gated)

Only after static acceptance: passive local telemetry and supervised ordinary operations first, then individually reviewed read-only requests if needed. Record model/firmware, preconditions, observations, timing and repeatability. No broad automatic execution, unsafe actuation, privacy bypass, continuous camera or cloud re-pairing.

## Phase C — Discovery LAB (gated)

After initial dynamic validation: versioned hypothesis-driven tests, explicit consent, safe stop, synthetic fixtures, redacted evidence, historical results and model applicability. No unrestricted command console. Integrate into Control Station later.

## Deferred backlog

| ID | Item | Boundary |
|---|---|---|
| UI-01 | Offline research GUI | Catalogue search, evidence filters, diagrams, synthetic bit/hex decoder, comparisons; JSON/CLI canonical |
| UI-02 | Plugin downloader GUI | Implemented; live Windows regression and community feedback remain |
| UI-03 | LAB GUI | Phase C only |
| MODEL-01 | S7 and other models | After a144 baseline unless needed for a static conflict |
| CS-01 | Control Station integration | Separate detected/manual furniture, obstacle and hardware layers; evidence-qualified telemetry |

No backlog item is approved for execution merely by inclusion.

## v0.10 supporting tooling (deferred except as needed)

- [x] Reproducible homogeneous integer/string object inventory and immediate-switch site index
- [x] Selected additional static enum tables published
- [ ] Candidate-by-candidate dispositions, dynamic/mixed objects, branch target analysis and independent reproduction

- [x] Expanded mixed/other object, array and adjacent-write candidate scan; validate immediate-switch targets
- [ ] Semantic switch classification and per-candidate dispositions; non-adjacent/dynamic data-flow tracing

- [x] Normal-flow branch and explicit function-reference boundary audit; exact literal grouping
- [ ] Exception-aware control flow, generator semantics, cross-block register tracking and semantic module attribution

- [x] Exception table layout and conservative exception-edge audit; bounded local constant tracking; 19 multi-write groups preliminarily classified
- [ ] Generator semantics, cross-block register tracking, full module attribution and candidate disposition

## v0.11 interface-focused progress

- [x] Confirm raw drying time, configured washing interval, status selector chunk format and batch setting response consumption.
- [x] Trace full carpet configuration and switch bit layout; document strict dynamic-record guards.
- [ ] Target missed cleaning reasons, mop error/suberror consumers, path-type associations and relevant map bridge/native transport. Retain unverified wire semantics and runtime-only questions.
