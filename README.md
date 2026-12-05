# Roborock Protocol Research

Independent research into Roborock binary maps, sensor telemetry, hardware capabilities and undocumented enumerations.

**Experimental snapshot 0.11.0 — 28 November 2026.** Static findings are not guarantees of firmware behaviour. Not affiliated with Roborock; no worldwide-first claim.

- [Plugin downloader and extractor](docs/plugin-download.md) — desktop GUI and CLI with regional product selection, ZIP verification and offline analysis-file extraction.
- [Control Station interface findings](docs/a144/interface-focused.md) — carpet flags, countdown telemetry, status selector encoding and safe dynamic-map validation.
- [Static analysis roadmap](ROADMAP.md) — active phase and acceptance gate.
- [Exception and local constant audit](docs/a144/exception-audit.md) — handler layout, structural validation and candidate review.
- [Normal-flow and candidate grouping audit](docs/a144/flow-groups.md) — branch target validation and exact literal grouping.
- [Extended enumeration inventory](docs/a144/enum-extended.md) — mixed literals, arrays, writes and switch-target validation.
- [Enumeration inventory](docs/a144/enum-inventory.md) — 2,438 literal candidates, reproducible scanner and additional enum tables.
- [Bytecode audit](docs/a144/bytecode-audit.md) — all a144 function boundaries reached; reference comparison.
- [Static follow-up](docs/a144/static-followup.md) — 69 status indices, cleaning estimate units, dynamic map and native inventory.
- [Timeline and dynamic map](docs/a144/timeline-dynamic-map.md) — event branches, two packed setting formats, incremental map consumers and diagrams.
- [Read-oriented RPC consumer audit](docs/a144/read-consumers.md) — 134-candidate coverage ledger, selected response schemas and capability gates.
- [a144 RPC dictionary](docs/a144/rpc-dictionary.md) — 388 distinct name candidates, two method tables, 27 selected parameter traces.
- [a144 capability encoding and packed status](docs/a144/consumer-traces.md) — traced consumers, bit diagrams and offline decoder.
- [a144 visual byte atlas — all 59 blocks](docs/a144/byte-atlas.md)
- [a144 enumeration reference — capabilities, states, cleaning and dock](docs/a144/enumerations.md)
- [Model-specific robot fault catalogue](catalogues/robot-faults-v0.1.json) — separate `get_status.error_code` namespace; vendor documentation and field evidence, not an exhaustive firmware table.
- [Coverage and open questions](docs/a144/coverage.md)
- [Extended a144 findings](docs/a144-extended.md) — furniture, obstacle metadata, map structures and application enumerations.
- [Extended a144 catalogue](catalogues/a144-extended-v0.2.json)
- [Protocol findings](docs/protocol-findings.md) — shared map inventory and a144 sensor, obstacle and hardware findings.
- [Machine-readable catalogue](catalogues/protocol-v0.1.json) — experimental schema 1.
- [Contributing and evidence standards](CONTRIBUTING.md)
- [Roadmap](ROADMAP.md)

Related work: [python-roborock](https://github.com/Python-roborock/python-roborock), [Local Roborock Server technical write-up](https://python-roborock.github.io/local_roborock_server/technical_writeup/), [LocalRock](https://github.com/DonSidro/LocalRock), [Valetudo](https://github.com/Hypfer/Valetudo), [Vacuum Map Parser](https://github.com/PiotrMachowski/Python-package-vacuum-map-parser-roborock), [Hermes-dec](https://github.com/P1sec/hermes-dec).

Publish original analysis, factual mappings and synthetic data only. No proprietary packages, decompiled code, private maps or credentials. MIT applies to original project material, not third-party software.

## S7 research

[Initial a15 plugin findings](docs/a15-plugin-v0.1.md) · [Machine-readable catalogue](catalogues/a15-plugin-v0.1.json). Static evidence only; hardware support unverified.
