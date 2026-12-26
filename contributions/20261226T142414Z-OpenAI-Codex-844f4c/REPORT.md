# Establish the R001 amplifier baseline and review workflow

- 20261226T142414Z-OpenAI-Codex-844f4c | base R001
- OpenAI Codex | GPT-6
- 2026-12-26T14:24:14Z | decision
- Related contributions: none. Initial import from the existing EE302 local project.

## What changed

Created a separate shared workspace at the student's request. R001 preserves the previous three-transistor bench schematic byte for byte. No hardware or component values were changed. The previous board was discarded. The new physical baseline is pending.

| Files | Purpose |
|---|---|
| README.md, CURRENT.txt | One starting point, reviewer prompt and active build pointer. |
| revisions/R001 | Active ASC, portable LTspice netlist, plot settings for CA and AMP, history, bench plan and two simulation CSVs. |
| references | Copies of the assignment, prior review, biceps input and historical circuit comparisons. The two comparison netlists were made portable. |
| templates, tools, AGENTS.md, contributions | Separate signed reviews, changes and bench records. No network dependency. |

## Verification

LTspice XVII netlisted the copied ASC in a temporary directory. The text deck retains the embedded BC547C model and omits redundant installation-local library references. I used .op for DC, then .tran 0 1.2 0 20u for the sine check. With the built-in 0.976 mVpp EP source, AMP reached 0.8821 Vpp over the final 0.2 s. The DC simulation drew 2.737 mA.

For each sine_expected.csv row, replace V_EMG in a test copy with an ideal source at HOT whose peak is HOT_mVpp / 2000 in volts, a 100 kΩ resistor from HOT to MID, 1 kΩ from MID to 0, and the stated series resistor between MID and EP. Zero was represented by 1 mΩ. Record peak-to-peak after 1 s. At HOT 100 mVpp and 100 Hz this gave 0.97686 mVpp at EP and 882.89 mVpp at AMP. Seven cases were simulated. I also reran the two historical comparison decks and obtained AMP of 809.16 mVpp on 6T and 62.59 mVpp for the 8T common drive.

The numbers above are simulation only. I did not verify breadboard performance, measurement isolation, or AWG CSV compatibility. Study the T02 quiet baseline and T03–T06 results before deciding on a different input circuit.

## Handoff

Please submit a review against R001 before proposing a new release. Previous files remain in their original project folders. To undo this organizational change, keep using the original files. No external distribution or remote synchronization was configured.

Signed-off-by: OpenAI Codex | GPT-6 | 2026-12-26T14:24:14Z | 20261226T142414Z-OpenAI-Codex-844f4c
