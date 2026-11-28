# Bytecode audit v0.9

Rechecked APK, ZIP and bundle hashes (catalogue). Earlier functions 647, 2423 and 12623 were not corrupt: the heuristic extracted the upper offset word without masking the adjacent frame-size bits. Corrected extended header extraction uses the two low 16-bit parts; six extended headers now resolve, including the three prior failures.

| Metric | Result |
|---|---:|
| Function boundaries reached | 34,803 / 34,803 |
| Decoded instruction boundaries | 1,238,750 |
| Observed opcode types | 158 |
| Integer-object candidates | 1,615 (unchanged) |
| Nearby named assignments | 1,212 (unchanged) |

The operand formats for opcodes 0–191 were compared against the [hermes-dec reference at a pinned commit](https://github.com/P1sec/hermes-dec/tree/2e796663e1fedb93dca51060797ebf3327b3fedb/src/hermes_dec/parsers). All matched. The reference also defines opcodes 192–205, none observed in this bundle. A second local boundary walk using the reference widths completed. This is an independent **reference comparison**, not a full independent disassembler run. Control flow, jump targets, exception tables and semantic interpretation remain unverified.

[Machine-readable results](../../catalogues/a144-bytecode-audit-v0.9.json). [Offline header audit](../../tools/audit_hbc_headers.py) accepts the raw extracted HBC file and optional version-matched operand format JSON. No execution or proprietary bytes published.

Next: full enum candidate ledger and review, dynamic/string/switch assignments, then RPC and telemetry closure. Other APK bundles and the full independent tool run remain open.
