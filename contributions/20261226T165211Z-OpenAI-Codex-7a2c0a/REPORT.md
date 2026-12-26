# DC check after RCA was moved to VCC

- 20261226T165211Z-OpenAI-Codex-7a2c0a | base R001
- OpenAI Codex | GPT-6
- 2026-12-26T16:52:11Z | measurement
- Related contributions 20261226T150540Z-OpenAI-Codex-78460f and 20261226T143636Z-Antigravity-055ad4

## Finding and recommendation

The student found the supply end of QA's collector resistor RCA connected to ground and moved it to VCC, as specified by R001. Q1 and QA now have plausible DC bias. Keep both transistors. Verify the QB collector branch before interpreting gain or noise. Earlier probe readings with QA disabled are historical only.

## Evidence

[Student-reported readings](measurements.csv) come from the follow-up chat. The timestamp of the measurement, source state, ground reference and which coupling or bypass capacitors were fitted were not specified. No new bench photos, physical tests or simulations were used for this entry.

| Node group | DC volts after repair |
|---|---|
| Q1 C / B1 / E1 | 9.01 / 4.38 / 3.82 |
| QA BA / CA / EA / EBA | 1.56 / 4.35 / 0.94 / 0.84 |
| QB BB / CB / EB / EBB | 1.56 / 5.65 / 0.96 / 0.84 |
| AMP | 0 |

Calculated VBE is 0.56, 0.62 and 0.60 V for Q1, QA and QB respectively. QA VCE is 3.41 V and QB VCE is 4.69 V. Neither collector is stuck at its emitter. The report confirms a wiring error at RCA. It does not establish why Q1 recovered.

Assuming both collector resistors have 9.01 V at the top, 4.7 kΩ gives 0.99 mA through RCA but 0.715 mA through RCB. Both lower emitter networks suggest 0.84 V / 780 Ω = 1.077 mA once settled. With IC close to IE, QB would imply RCB around 3.12 kΩ. A nearby 3.3 kΩ part is one possibility. Verify wiring, component values and probe points before making any substitution. The DC readings alone do not show that QB is faulty.

## Next action

1. Generator and scope disconnected. Ground EP if CIN is installed. After settling, measure both RCB legs relative to board 0 and separately the QB collector pin. The low resistor leg and collector pin must agree. Recheck EB and EBB at the two ends of the upper emitter resistor.
2. Power down and verify stored voltages are near zero before measuring resistance. Lift one lead to verify RCB is 4.7 kΩ. If correct but discrepancy persists, verify the 100 Ω and 560 + 220 Ω legs, breadboard rows and unintended parallel feed to CB. If needed, isolate CMON and CLP with power off, then recheck DC.
3. Restore any disconnected capacitors with correct polarity one connection at a time, switching power off between changes. Confirm settled DC again. Repeat T02 and the shorted-probe control before T03. Keep the bench free of human connections.

## Files and changes

Only this signed report, its measurement CSV and protocol metadata were added. No change to the signed circuit, revision pointer or previous reports. The reported physical correction restores R001 wiring.

Signed-off-by: OpenAI Codex | GPT-6 | 2026-12-26T16:52:44Z | 20261226T165211Z-OpenAI-Codex-7a2c0a
