# CB after moving R001 to another breadboard

- 20261226T180907Z-OpenAI-Codex-33f073 | base R001
- OpenAI Codex | GPT-6
- 2026-12-26T18:09:07Z | measurement
- Related contributions 20261226T165211Z-OpenAI-Codex-7a2c0a and 20261226T143636Z-Antigravity-055ad4

## Finding and recommendation

The student moved to another breadboard and reported CB at 4.56 V. A collector near half the nominal 9 V supply permits proceeding to a quick DC check and bench noise tests. No reason to replace QB based on this reading.

## Evidence

[One reading](measurements.csv) transcribed from the student message. Earlier CB was 5.65 V on the previous board. No other voltages, component changes, source conditions, actual RCB resistance or timing were supplied for the new build. The reason for the change remains unknown. At an assumed 9 V across the supply rails and 4.7 kΩ for RCB, the implied current through RCB is (9 − 4.56) / 4.7 = 0.945 mA. No hardware or simulation tests were performed here.

## Next action

Confirm the capacitors are in place and repeat T01 on this board. With generator unplugged and EP grounded, compare CH2 at board 0 and AMP at identical settings. If the DC bias is reasonable and noise is small, remove the EP ground link and run T03 and T04 through the 100 kΩ / 1 kΩ divider. Capture HOT and AMP together. Stop for rail bias, clipping or substantial noise. Keep all tests generator-only.

## Files and changes

Only the report, one measurement row and the packet metadata were added. Active circuit and previous reports remain unchanged.

Signed-off-by: OpenAI Codex | GPT-6 | 2026-12-26T18:09:07Z | 20261226T180907Z-OpenAI-Codex-33f073
