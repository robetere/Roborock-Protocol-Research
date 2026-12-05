# Sensor Event Timing Lab — offline first
## Evidence
The supported RRMap block 51 records expose X/Y/type/status only. The official application also uses get_rt_clean_detail and get_clean_detail with event fields i/t/e. Static references: a144-timeline-map-v0.7.json and a144-byte-layouts-v0.3.json. Timestamp units and individual bumper coverage are not established. The Events selector (index 64 in a144-interface-v0.11.json) is a further research candidate, not an authorized standalone command.
## Stages
1. Static trace: determine time-field origin, conversions, event types and live/historical cursor rules.
2. Offline analysis: run python tools/sensor_timing_lab.py capture.json on a local authorized capture. Input contains method, received_at_ms, optional session_start_ms, result.events and optional anchors (index, utc_ms, uncertainty_ms). The analyzer tests Unix seconds/milliseconds and session elapsed seconds/milliseconds, retains ties, and never promotes compatibility to verification. Synthetic tests need no robot.
3. Passive evidence during ordinary operation: use existing authorized, local-only telemetry, with receipt time and map/firmware scope; no new robot commands or camera activation. Real payload availability depends on the deployed recorder; this lab does not connect to TrueNAS or the robot.
4. Any new parameterized read probe requires independent static review, explicit operator authorization, bounded timeout/rate and existing model checks. No motion, cleaning starts, log upload or cloud dependency.
5. Validate occurrence identity and timestamp independently during normal operation (synchronized observation, preferably on site). Remote evidence can be considered if clock alignment, latency and observation quality are measured. No deliberately induced impacts.
6. Only after verification: individual occurrence-time markers, density-adaptive visual grouping, legacy discovery batches and separately labeled inferred times. Preserve every original record and time provenance.
## Acceptance
Separate clock semantics, event identity, ordering, receipt latency, repeated records and firmware scope. Multiple compatible hypotheses are unresolved; no automatic production promotion or history rewriting. No live evidence collected by this package.
