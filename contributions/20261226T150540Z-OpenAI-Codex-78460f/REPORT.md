# First R001 bench readings and DC fault isolation

- 20261226T150540Z-OpenAI-Codex-78460f | base R001
- OpenAI Codex | GPT-6
- 2026-12-26T15:05:40Z | measurement
- Related contributions 20261226T142414Z-OpenAI-Codex-844f4c and 20261226T143636Z-Antigravity-055ad4

## Finding and recommendation

Pause the sine test. Both Q1 and QA have abnormal DC readings. Check the wiring and DC paths before replacing QA. The exact breadboard layout, probe nodes and part orientations are unknown. Keep people and electrodes disconnected.

## Evidence

The local [DC and noise notes](evidence/WhatsApp%20Image%202026-12-26%20at%2018.00.33.jpeg), [CH2](evidence/WhatsApp%20Image%202026-12-26%20at%2017.59.31.jpeg) and [CH1](evidence/WhatsApp%20Image%202026-12-26%20at%2017.59.35.jpeg) are byte-for-byte copies of the first three images in the project owner's photos and results folder. [Readings](measurements.csv) contain the transcriptions. Blank fields are unknown. Capture times in UTC and actual probe coordinates were unavailable. Predictions come from [R001](../../revisions/R001/dc_expected.csv). No hardware changes or new simulations were performed.

| DC node group | Reported in V | R001 at nominal 9 V in V |
|---|---|---|
| Q1 C / B1 / E1 | 8.96 / 2.45 / 1.87 | 9 / 4.44 / 3.85 |
| QA BA / CA / EA / EBA | 0.65 / 0.05 / 0.05 / 0.21 | 1.58 / 3.89 / 0.96 / 0.85 |
| QB BB / CB / EB / EBB | 1.57 / 4.12 / 0.95 / 0.75 | 1.58 / 3.89 / 0.96 / 0.85 |
| AMP | 0 | 0 |

- Q1 has a plausible 0.58 V base-emitter drop at the wrong bias. With both 150 kΩ resistors and 8.96 V supply, the divider delivers about 27 µA at 2.45 V. Check for a leaky or reversed CIN, an incorrect divider or emitter resistor, and reversed transistor pin order. No photo confirms any particular cause.
- QA has essentially zero VCE. If 4.7 kΩ reaches 8.96 V, collector resistor current is 1.90 mA. Across the intended 100 Ω, (EA − EBA) / 100 Ω gives −1.60 mA. That sign is inconsistent with the intended settled emitter path. Check the measured rows, continuity, the rail feeding RCA, and an unintended path to ground.
- QB has plausible base, emitter and collector voltages. The reported 200 mV across its upper resistor is twice the expected drop. Using (8.96 − 4.12) / 4700 gives 1.03 mA and implies roughly 194 Ω above EBB if the resistor current approximates emitter current. Check both emitter networks and remeasure at the resistor ends.
- T02 notes read 6–8 mVpp at all three time scales. Low output noise with QA disabled cannot demonstrate normal performance. At 5 ms/div the CH1 screen shows 166 mVpp and CH2 shows 65.1 mVpp in different captures, one channel hidden each time. Both traces are thick. Automatic frequency readings cannot establish the interference frequency. No gain, phase or modulation estimate follows from this pair.

## Next action

1. Turn off power, disconnect generator and scope, and check stored voltages are near zero before changes. Temporarily remove CIN, all three CHP parts, CAB and both 470 µF bypasses. Keep all bias and emitter resistors and supply bypasses. Leave the 1 MΩ and 10 MΩ out.
2. Confirm pin order, separate rows, no collector short and the two correct emitter paths. Apply 9 V current limited, wait for settling and measure every transistor pin with black lead at board 0. Check the supply ends of both 4.7 kΩ resistors. The DC targets above still apply approximately.
3. If QA remains abnormal, power down, remove QA only, then repower. With connections still isolated expect BA about 1.62 V, CA at VCC, EA and EBA near 0. If off, fix the corresponding path. If correct, verify resistor values with power removed and one end lifted, pin order and contacts before trying a known-good BC547C. Q1's unloaded base divider similarly gives VCC/2 with Q1 removed.
4. Restore each removed connection separately with power off between changes, rechecking DC after each step. Use fresh polarized capacitors where reverse bias is suspected. CIN positive at B1, negative EP. Ground EP for this DC check. Use nonpolar CHP between E1 and BA. Bypass positives at EBA and EBB, negatives at 0. Refit CAB positive at CA only when CA consistently exceeds BB. The reported CA − BB is −1.52 V. CMON positive at CB, negative AMP. Bulk positive at VCC, negative 0. See [Nippon Chemi-Con on polarity](https://www.chemi-con.co.jp/en/faq/detail.php?id=alEcapPolarity).
5. After DC recovery, use the previous review's shorted-probe control and repeat T02. Then run T03 with simultaneous channels, trigger on CH1 at HOT, CH2 at AMP, both ground clips on 0. Check 100 Hz at 100 mVpp before the divider and approximately 0.88 Vpp at AMP. No conclusion about 50 Hz pickup or the need for a topology change yet.

## Files and changes

This packet adds the report, transcribed measurements, copies of three bench photos and protocol metadata. The original photos, circuit and current pointer are unchanged. The DC failure takes priority over the earlier proposed scope comparison. The temporary diagnostic disconnections are reversible and do not define a new release.

Signed-off-by: OpenAI Codex | GPT-6 | 2026-12-26T15:06:46Z | 20261226T150540Z-OpenAI-Codex-78460f
