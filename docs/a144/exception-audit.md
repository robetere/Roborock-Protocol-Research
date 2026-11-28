# Exception-aware structural audit — v0.10.3

[Machine-readable findings](../../catalogues/a144-exceptions-v0.10.3.json) · [Offline audit tool](../../tools/audit_hbc_exceptions.py)

Verified the ZIP and bundle SHA-256 and ran the audit on the original a144 bytecode. Compared exception-table format with pinned [Hermes-dec parser](https://github.com/P1sec/hermes-dec/blob/2e796663e1fedb93dca51060797ebf3327b3fedb/src/hermes_dec/parsers/hbc_file_parser.py). No application execution.

## Exception tables

![Handler record](../../diagrams/a144/hermes-exception-record.svg)

After alignment, a little-endian 32-bit count precedes 12-byte records. Each record contains start, exclusive end, and target, all function-relative bytecode offsets. End can equal function length. The normal and extended function headers have different info-location handling.

| Metric | Count |
|---|---:|
| Functions decoded | 34,803 |
| Functions with handler tables | 1,596 |
| Handler records | 2,062 |
| Valid ranges and targets | 2,062 |
| Targets beginning with Catch | 2,062 |
| Invalid exception records | 0 |
| Previously unreached instructions | 25,425 |
| Reached by adding exception edges | 18,487 |
| Remaining unreached | 6,938 |

The graph conservatively treats every protected instruction as potentially throwing. This is not proof of actual reachability. Generator semantics, throwability and handler precedence remain incomplete; never label the remaining instructions dead code.

## Local constant-origin tracking

Track literal loads, moves and selected property writes within block boundaries. Clear tracked facts at block leaders and unmodelled instructions. Do not evaluate JS or infer computed values. In the original bundle this identifies 17,360 property-write candidates, 670 with nonadjacent constant origins; 12,512 of the candidates have a tracked fresh-object origin. These are a different filtered subset from the previous adjacent-write scan, not additive counts.

19 fresh-object groups contain multiple tracked constant writes. All 19 were preliminarily inspected against the decoded properties:

| Function | Object offset | Constant writes | Observation |
|---:|---:|---:|---|
| 6532 | 516 | 2 | layout properties |
| 7636 | 545 | 2 | layout properties |
| 11848 | 43 | 57 | graphics node type library enumeration |
| 13263 | 98 | 3 | interpolation/extrapolation library labels |
| 14150 | 430 | 2 | map UI bookkeeping |
| 15052 | 246 | 2 | layout properties |
| 17412 | 956 | 2 | image dimensions |
| 17641 | 1340 | 2 | SVG rendering attributes |
| 18312 | 79 | 2 | visibility/editing flags |
| 18376 | 79 | 2 | visibility/editing flags |
| 18424 | 17 | 2 | visibility/editing flags |
| 22050 | 2084 | 2 | SVG rendering attributes |
| 22050 | 2653 | 2 | SVG rendering attributes |
| 22119 | 49 | 9 | network library connection type enumeration |
| 22119 | 147 | 4 | network library cellular generation enumeration |
| 24830 | 3644 | 2 | layout properties |
| 25627 | 21 | 2 | carpet setting request construction; parameter-dependent, not an enum; further RPC review |
| 30789 | 301 | 2 | loading/refresh flags |
| 32909 | 658 | 2 | scroll view properties |

The graphics and networking library groups are not robot wire enums. The carpet setting request construction is not an enum and remains for the RPC phase. No actuator parameters or execution examples are published. These classifications do not exclude the full enclosing module; module attribution and the larger literal inventory remain open.

## Reproduce

```sh
python tools/audit_hbc_exceptions.py /path/to/index.android.bundle --summary
```

Omit summary for local function/offset metadata. No literal values or proprietary code are emitted. Preserve the bundle hash. The published implementation mirrors the local audit, but independent reproduction remains outstanding.

## Next

Generator resume semantics, cross-block reaching definitions and dynamic object construction, conditional comparison chains, module attribution and full candidate dispositions. Static analysis remains active; no firmware acquisition, dynamic analysis or LAB.
