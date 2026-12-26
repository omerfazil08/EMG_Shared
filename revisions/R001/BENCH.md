# R001 · Generator-only bench card

**Stop at AMP.** Q1 is an emitter follower. QA and QB provide voltage gain. AMP is the AC-coupled signal after CMON. No rectifier, envelope, differential pair or body connection belongs in this test.

## Assemble with power off

Use the [schematic](Q1_QA_QB_Bench.asc) and [plain-text netlist](Q1_QA_QB_Bench.cir). Match BC547C pin order to the actual manufacturer’s datasheet. Verify continuity across split breadboard rails and check for a short between the two supply rails. Use short wires. Leave room for the output stages.

| Part of board | Wiring and values |
|---|---|
| Supply | 9 V across VCC and 0. 47 µF positive to VCC. Two 100 nF bypass capacitors across the rails, close to the transistors. |
| Q1 | 1 µF from EP to B1, positive toward B1. 150 kΩ to VCC and 150 kΩ to 0 bias B1. Collector to VCC. E1 to 0 through 10 kΩ. |
| QA | E1 through 530 nF to BA. Use 330 nF + 100 nF + 100 nF in parallel, preferably nonpolar. BA to VCC through 100 kΩ and to 0 through 22 kΩ. CA to VCC through 4.7 kΩ. |
| QB | CA through 2.2 µF to BB, positive toward CA. Repeat the 100 kΩ / 22 kΩ bias and 4.7 kΩ collector resistor. |
| Both emitters | EA or EB → 100 Ω → EBA or EBB → 560 Ω → 220 Ω → 0. The 470 µF bypass goes across the entire lower 780 Ω only. Positive lead to EBA or EBB. Do this twice. |
| Output | CB to 0 via 100 nF (CLP). CB through 1 µF (positive to CB) to AMP. AMP to 0 via 100 kΩ. Leave CSPLIT disconnected. |

## Scope and source

Use one generator output. In the previous photo the cable was on CH2. Check the active channel. Keep all instrument returns on board node 0. Match probe switches to scope settings. Use normal acquisition for all saved baselines. Record any averaging separately.

```text
   HOT                MID             EP
GEN out ─── 100 kΩ ────●── jumper ─────●── CIN ── B1
                       │
                      1 kΩ
                       │
GEN return ────────────●── board 0
```

Set a 100 Hz sine with 0 V offset. Verify **100 mVpp at HOT** before the divider with a high-impedance scope input. Use 20 mV/div here. The generator display may depend on load setting. Expect about 0.977 mVpp at EP. Avoid measuring a 1 mV signal with a long probe ground as your reference. In simulation V_EMG is already at EP. Do not add a second divider.

## First session

| ID | Test | What to record |
|---|---|---|
| T00 | Power off. Inspect wiring, rail continuity and component polarity. | Actual values, part grade, supply and rail findings. |
| T01 | Generator disconnected. Link EP to 0 before CIN. Apply 9 V. Wait 5 s. | DC readings against node 0. B1 4.44, E1 3.85, BA/BB 1.58, CA/CB 3.89, EA/EB 0.96, EBA/EBB 0.85, AMP 0 V. Simulation draws about 2.74 mA. Use the supply display if available. |
| T02 | Same grounded input. Then compare with the divider attached and HOT tied to 0, generator unplugged. | AMP AC RMS and Vpp in each case, at the same gain and record length. Check for a 20 ms period. Save both. |
| T03 | Remove the grounding jumper. Drive HOT at 100 mVpp, 100 Hz. | Trigger on HOT. CH1 HOT 20 mV/div. CH2 AMP 200 mV/div DC. Use 2 ms/div, then 20 ms/div. Expect an unclipped AMP near 0.883 Vpp. Check CA separately using AC coupling around 5–10 mV/div. Expect about 26 mVpp, inverted. |
| T04 | Reduce HOT to 30 mVpp, hold 100 Hz. | Expect AMP about 0.265 Vpp. Compare with T02. Return to 100 mVpp. |
| T05 | At fixed 100 mVpp HOT try 20, 50, 100 and 450 Hz. | Expect about 0.591, 0.842, 0.883 and 0.589 Vpp at AMP. Use 2–5 visible cycles. A 50 Hz response is expected in this passband. |
| T06 | 100 Hz, 50 cycles, internal repeat every 2 s. Test 100 then 30 mVpp HOT. | 200–250 ms/div, Normal acquisition. Save five bursts per level. Compare 250 ms of quiet with the central 250 ms of each burst using AMP AC RMS. No ENV node exists here. |
| T07 | Power down between changes. Replace only the MID-to-EP jumper with 10 kΩ then 47 kΩ in series. Leave 1 kΩ from MID to 0. Use 100 mVpp HOT at 100 Hz. | Expect AMP about 0.778 then 0.540 Vpp. Restore the jumper. This tests source loading, not common-mode rejection. |

Targets are nominal. Use [DC](dc_expected.csv) and [AC](sine_expected.csv) for numerical comparisons. If CA or CB sits near a rail, inspect DC wiring before increasing signal. If the waveform clips, lower the drive. If results drift, save simultaneous HOT and AMP captures, then CA and AMP. Record the settings before changing anything.

**Working decision.** Check that all five AMP burst centres exceed their adjacent quiet windows, the weaker input gives a smaller repeatable response and no peaks flatten. If weak activity overlaps noise, quantify the 50 Hz component and probe pickup before adding gain. With amplification verified, evaluate output processing separately. This is a project criterion only. A generator test cannot validate a human interface.

Copy [measurements.csv](../../templates/measurements.csv) into the contribution. Use one row per reading or window, with units. Include equipment settings and filenames. Label a calculated EP value as estimated.
