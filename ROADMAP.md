# Roadmap

- [x] Initial shared APK analysis
- [x] Initial a144 plugin analysis
- [ ] Reproduce generic retrieval on additional models
- [x] Extended a144 furniture, floor and map UI enum extraction (partial pass)
- [x] First whole-bundle integer-literal sweep and 59-block visual atlas
- [ ] Review remaining enum candidates and trace wire consumers
- [ ] Dynamic / string / switch enum sweep; independent disassembler cross-check
- [ ] Full map decoder and units audit
- [ ] Read-only capability and telemetry catalogue
- [ ] Passive hardware validation
- [ ] S7 and other model comparison
- [ ] Independent reproduction
- [ ] Separate firmware research

- [x] Trace generic hexadecimal capability decoder and selected callers
- [x] Extract packed dock/robot/washing/mop-change status fields
- [ ] Trace remaining capability predicates, exact RPC bindings, raw drying timer, dock subfield meanings

- [x] Initial central RPC wrapper/module inventory, two naming tables and selected read-oriented parameter/response traces
- [ ] Trace remaining direct and symbolic wrappers, dynamic/native paths, model-specific predicates and read-only field units

- [x] First property-reference sweep across 134 read-oriented method candidates
- [x] Selected cleaning, dock, object-description, map setting and debug response traces
- [ ] Review remaining candidate callers and indirect references, exact event item structures and raw units

- [x] Initial timeline event envelope and selected display branches; packed settings decoder
- [x] Trace dynamic-map nonce, data ID and update consumers
- [ ] Exhaustive event payload dictionary and timestamp units; dynamic map diff schema; complete particular-status selector ordering

- [x] Recover 69-entry ordered selective-status map and cleaning estimate display units
- [x] First native library inventory and selected ELF metadata checks
- [x] Experimental read-only firmware acquisition helper
- [ ] Live firmware metadata check (no pairing or update), package retrieval if exposed
- [ ] Remaining timeline and dock semantics, dynamic map patch layout, selector chunk constants, native JNI tracing and function bodies
