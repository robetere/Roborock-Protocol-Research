# Research workflow

For each candidate record stable source hash, namespace, function ID/offset or layout, consumer, evidence, limitations and disposition.

| Status | Meaning |
|---|---|
| Unreviewed | Scan candidate only |
| Static identified | Literal or structure found |
| Static traced | Relevant data flow traced |
| Static reproduced | Independent tool/reviewer reproduces finding |
| Alias / duplicate | Linked without collapsing distinct namespaces |
| Excluded | Reason and boundary recorded |
| Static blocked | Attempts and missing evidence documented |
| Runtime needed | Static leads exhausted; concrete observation required |
| Hardware observed | Later phase, repeatable owner-authorised evidence |
| Independently reproduced | Independent runtime confirmation |

Do not treat literal discovery or boundary coverage as semantic completeness. Review every candidate, document failed approaches and preserve source versions. Publish factual results, original diagrams, offline tools and synthetic tests; do not publish proprietary disassembly, packages, private maps or credentials. See [roadmap](../ROADMAP.md) and [contributing](../CONTRIBUTING.md).
