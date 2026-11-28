# Contributing

Provide model, firmware when relevant, source package hash, numeric namespace, value, interpretation and reproduction notes. Evidence levels: hypothesis, static (code-supported), hardware observed, independently reproduced. Never infer command support from a lookup table. Preserve unknown values.

For static research, inspect ZIP members without executing them, hash inputs, analyse parser code and Hermes bytecode with tools such as Hermes-dec. Record function indices and offsets against exact hashes. Credit related research. Do not redistribute third-party software or decompiled code. Do not publish private maps, credentials, signed URLs or personal data.

Hardware validation: camera off, safe isolated objects, empty baseline, repeat independent supervised ordinary cleaning passes. Missing detection is inconclusive. No deliberate collisions or real pet waste.

## First contribution

Open the [coverage register](docs/a144/coverage.md), select one unresolved value, retrieve your own plugin using [the guide](docs/plugin-download.md), compare hashes, and submit an issue with the finding template. For a byte-layout correction, update the JSON record, relevant original SVG and Markdown description together; offsets must be payload-relative, widths in bytes, optional fields explicit, unknown bytes retained. Include a synthetic fixture or independent source trace. Run `python -m unittest discover -s tests -v` before a pull request.
