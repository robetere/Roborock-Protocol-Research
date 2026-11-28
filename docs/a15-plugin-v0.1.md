# S7 (a15) static plugin research v0.1.0

Source: user-supplied plugin revision 23, Hermes bytecode v96. Offline boundary walk decoded all 25,204 function headers/instruction ranges with zero boundary failures. Literal object extraction and adjacent property assignment identify 24 named integer tables (131 entries). Exact string-table lookup identifies 17 selected RPC candidates; these are not traced calls. The JSON records function IDs, relative instruction offsets, string IDs and source hashes. No robot commands were sent.

## Dashboard implications

- State 4 is REMOTE; state 7 is SEARCH_FOR_DOCK in this plugin's RobotStateCode table. Do not silently reuse a144 state labels; firmware evidence is still required.
- Fan settings: 101 silent, 102 standard, 103 strong, 104 max, 105 no suction, 108 max plus. Water: 200 none, 201 low, 202 medium, 203 high, 207 custom, 208 max. Mop routes: 300 normal, 301 intensive, 303 slow intensive, 304 fast. The presence of these labels does not establish supported options on a standard S7.
- Separate cleaning progress from clean type and UI mode; in_cleaning distinguishes unfinished global/zone/segment sessions in the static enum. Field association requires live read-only corroboration.
- Room/zone, fan/water/mop writes require parameter callsite and capability validation before enabling. Dock-specific tables and video/pet patrol strings may represent shared code for other models.

## Reproduction

Use the existing v96 literal inventory approach in tools/inventory_hbc_enums.py on the archive's index.android.bundle, retaining named integer literal values and matching source function/offset. Filter out layout/style objects. Validate the bundle SHA-256 against the catalogue. The bytecode boundary walk does not establish full semantic decompilation. Keep the proprietary archive and disassembly local.

Machine-readable evidence: [a15-plugin-v0.1.json](../catalogues/a15-plugin-v0.1.json).
