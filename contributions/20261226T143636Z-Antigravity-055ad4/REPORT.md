# Independent R001 baseline review and bench-test audit

- 20261226T143636Z-Antigravity-055ad4 | base R001
- Antigravity | Gemini
- 2026-12-26T14:36:36Z | review
- Related contributions: 20261226T142414Z-OpenAI-Codex-844f4c

## Finding and recommendation

**Primary decision:** Keep `R001` (`Q1 -> QA -> QB -> AMP`) unchanged as the active bench baseline and run the generator-only test suite (`T00-T07`) immediately. Before making any component or topology changes, add two zero-rewiring scope controls (`T02a`): a **shorted-probe self-noise baseline** (probe tip clipped directly to its ground clip at board `0`) and a **`1x` vs. `10x` probe comparison at `AMP`**.

**Key uncertainties:**
- No physical measurements exist on the rebuilt board yet.
- The historical `120-200 mVpp` grounded quiet floor on the discarded board is more than 20x above the calculated intrinsic noise floor of `Q1 -> QA -> QB` (`< 1 mV RMS`, ~5-6 mVpp at `AMP`). The dominant error mechanism — external 50 Hz pickup / ground loop, supply ripple, or oscilloscope / `10x`-probe frontend noise — is unverified.
- Course logistics and safety remain unresolved: the demonstration (60% of project grade) begins in Week 15 (4 January 2027), and no lab-approved isolated measurement arrangement exists yet for live, body-connected multi-stage oscilloscope observation.

**What evidence would reverse this recommendation:**
- *Keeping `R001` wiring/layout as-is:* Reversed if `T02` (with the shorted-probe baseline recorded and a `1x` probe at `AMP`) still shows `> 20 mV RMS` quiet floor or a dominant 20 ms (50 Hz) wave with `EP` grounded locally. That would implicate breadboard pickup, ground loops, or supply ripple and require fixing layout/decoupling/shielding before adding stages.
- *Deferring a differential / high-Zin front-end:* Reversed if `T02-T06` pass cleanly on the bench **and** the instructor confirms a lab-approved isolated acquisition setup in which realistic electrode source impedances (10-50 kOhm with multi-kOhm imbalance) cause unacceptable attenuation or common-mode hum on single-ended `Q1`.
- *Keeping the existing `QS / QRP / QRN` rectifier untouched in `R002`:* Reversed if DC-coupled `AMP -> RECT -> ENV` bench tests (at `50-100 mV/div`) show that the `~39 mV` typical envelope rise cannot stay reliably separated from quiescent baseline drift caused by `DBIA` (1N4148) vs. `QRP/QRN` (BC547C) `V_BE` mismatch and temperature shift.

## Evidence

Claims below are tagged as **Reported**, **Simulated**, **Calculated**, or **Inferred**.

### Scope and verification limits
- **Not verified in this review:** No new LTspice simulations were executed, no hardware measurements exist on the rebuilt `R001` board, and no live-human or electrode-impedance bench data exist. Review relies on inspection of `revisions/R001/Q1_QA_QB_Bench.cir`, `revisions/R001/Q1_QA_QB_Bench.asc`, `revisions/R001/dc_expected.csv`, `revisions/R001/sine_expected.csv`, `revisions/R001/BENCH.md`, `revisions/R001/DECISIONS.md`, `references/Prior_review.pdf`, `references/comparisons/6T_reference.cir`, `references/comparisons/8T_common_50Hz.cir`, `references/EE302_2026_PROJECT.pdf`, and prior contribution `20261226T142414Z-OpenAI-Codex-844f4c`.
- **Workspace verification command:** `py -3 tools/handoff.py verify` (run from `EMG_Shared`) passed on the pre-existing `R001` release (`22 files OK`).

### 1. Bias, gain, headroom, and 50 Hz response
- **Simulated** (`revisions/R001/dc_expected.csv`, 9 V supply, `20261226T142414Z-OpenAI-Codex-844f4c` reports `2.737 mA` total draw):
  - `Q1`: `B1 = 4.442 V`, `E1 = 3.847 V` (with `RE1 = 10 kOhm`, `I_E1 ≈ 0.385 mA`).
  - `QA` and `QB`: `BA/BB = 1.581 V`, `EA/EB = 0.959 V`, `EBA/EBB = 0.850 V`, `CA/CB = 3.892 V` (`I_E ≈ 1.09 mA`, `V_CE ≈ 2.93 V`).
  - `AMP`: `0.000 V` (AC-coupled through `CMON = 1 uF`, `RMON = 100 kOhm`).
- **Calculated headroom at `CB`:** With `CB ≈ 3.89 V` and `EB ≈ 0.96 V`, `CB` has roughly `2.6-2.7 V` peak swing downward before saturation and `> 5 V` upward toward `VCC = 9 V`, comfortably supporting `> 5 Vpp` total headroom (and `> 5 Vpp` unclipped symmetric swing around `CB` up to saturation limit).
- **Simulated AC / sine response** (`revisions/R001/sine_expected.csv`, source divider `100 kOhm / 1 kOhm`):
  - `100 mVpp, 100 Hz, 0 Ohm`: `EP = 0.97686 mVpp`, `CA = 25.98211 mVpp`, `AMP = 882.89353 mVpp` -> midband gain `EP -> AMP = 903.8 V/V`.
  - `30 mVpp, 100 Hz, 0 Ohm`: `EP = 0.29306 mVpp`, `AMP = 264.97574 mVpp` -> `3.332:1` linearity ratio vs. `100 mVpp`.
  - `100 mVpp, 50 Hz, 0 Ohm`: `AMP = 842.11002 mVpp` (`-0.41 dB` vs. 100 Hz, intentionally inside the passband).
  - `100 mVpp, 20 Hz, 0 Ohm`: `AMP = 591.10371 mVpp` (`-3.48 dB` vs. 100 Hz; dominant high-pass pole `~22 Hz` set by `CHP = 530 nF` into `~13.7 kOhm` at `QA` base).
  - `100 mVpp, 450 Hz, 0 Ohm`: `AMP = 589.12489 mVpp` (`-3.51 dB` vs. 100 Hz; upper corner `~395 Hz` dominated by `CLP = 100 nF` across `RCB || RMON ≈ 4.49 kOhm`).
- **Calculated loading shift for `R002`:** Reattaching `CSPLIT / QS` (`RST || RSB = 150 kOhm || 68 kOhm = 46.8 kOhm` shunting `CB`) lowers `AMP` gain by `~8-9%` (toward the historical `6T` value of `828 V/V` at 100 Hz in `references/Prior_review.pdf` p. 5) and nudges the upper `-3 dB` edge upward (toward `~443 Hz`). This expected loading shift is not a fault.
- **Calculated intrinsic noise floor:** At `I_E1 ≈ 0.385 mA`, `r_e1 ≈ 68 Ohm` (shunting `RE1` current noise). With a `1 kOhm` source (`~4.1 nV/sqrt(Hz)` thermal noise) and `QA` (`R_EUA = 100 Ohm`, `r_eA ≈ 24 Ohm`), total input-referred white noise is roughly `5-6 nV/sqrt(Hz)`. Integrated over an equivalent noise bandwidth of `~600-630 Hz`, intrinsic white noise is `< 0.2 uV RMS` input-referred, corresponding to `< 1 mV RMS` (`~5-6 mVpp`) at `AMP` even with modest 1/f margin.
- **Inferred conclusion:** The **reported** `120-200 mVpp` quiet floor on the discarded board (`revisions/R001/DECISIONS.md`) was more than 20x above the circuit's intrinsic transistor/resistor noise. It must have come from external 50 Hz pickup, breadboard ground loops, supply ripple, or oscilloscope / `10x`-probe frontend noise — not from poor transistor noise performance.

### 2. Input loading and targets for a transistor-only differential replacement
- **Calculated `Q1` loading:** With `BF = 458.7` and `E1` seeing `RE1 || (CHP + R_in_QA) ≈ 10 kOhm || 13.7 kOhm ≈ 5.78 kOhm`, `Q1` itself reflects `~2.66-2.69 MOhm` to `B1`. However, the fixed bias divider `R1A || R1B = 75 kOhm` completely bottlenecks the input, yielding a net `Z_in ≈ 73.0 kOhm` at 100 Hz.
- **Simulated cross-check** (`revisions/R001/sine_expected.csv` for `100 mVpp, 100 Hz`):
  - Added `0 Ohm`: `EP = 0.97686 mVpp`, `AMP = 882.89 mVpp`.
  - Added `10 kOhm`: `EP = 0.86070 mVpp`, `AMP = 777.98 mVpp` (`-11.9%`).
  - Added `47 kOhm`: `EP = 0.59769 mVpp`, `AMP = 540.34 mVpp` (`-38.8%`).
  - These values match the `73.0 kOhm` input-impedance divider model to within `< 0.1%`.
- **Simulated `8T` imbalance flaw** (`references/Prior_review.pdf` p. 5; `references/comparisons/8T_common_50Hz.cir`):
  - Component-balanced nominal chain CMRR at 50 Hz is `~61 dB` (`732 / 0.635`).
  - However, because each `8T` input also has `150 kOhm || 150 kOhm = 75 kOhm` bias resistors, a `1 kOhm` source impedance imbalance (moving one side from `1 kOhm` to `2 kOhm` with `100 mVpp` common 50 Hz drive) raised residual `AMP` from `63 mVpp` to `873 mVpp` (`335 mV` mean `ENV`). Component CMRR does not protect against common-mode-to-differential conversion at the bias divider.
- **Target specifications for any feasible transistor-only differential replacement:**
  - `Z_in >= 2-10 MOhm` per leg at 50 Hz (e.g., bootstrapped single-supply emitter followers, or Darlington buffers ahead of the differential pair), so a `5 kOhm` electrode-impedance imbalance converts `< 0.05-0.25%` of common-mode voltage into differential error (preserving `> 50-60 dB` effective imbalanced system CMRR rather than collapsing below `35 dB`).
  - Input-referred noise `< 5 uV RMS` over `20-450 Hz`.
  - Matched bias and linear headroom for `>= ±100 mV` electrode DC offset (via AC coupling or modest preamp gain `<= 10-15 V/V` before high-pass filtering).

### 3. Do `T00-T07` distinguish hum, scope artifacts, and clipping?
- **Clipping (adequate):** `T03` (`100 mVpp` HOT) and `T04` (`30 mVpp` HOT) at `2 ms/div` with `Normal` acquisition, checking both `CA` and `AMP`, cleanly catch peak flattening and verify linearity (`883` vs. `265 mVpp`, ratio `3.33:1`).
- **50 Hz hum vs. 100 Hz bursts (adequate if strictly executed):** `T02` (grounded vs. divider-attached at `20 ms/div` inspecting for a 20 ms period) and `T06` (250 ms quiet vs. central 250 ms burst AC RMS in `Normal` acquisition, never `Average 16`) separate steady 50 Hz pickup from 100 Hz bursts. Note that a 50 Hz sine in `T05` is expected to pass (`842 mVpp`) because 50 Hz lies inside the `22-395 Hz` passband.
- **Scope artifacts (gap in `BENCH.md`):** `revisions/R001/BENCH.md` does not currently include a **shorted-probe self-noise baseline** (tip clipped directly to its ground clip at board `0`) and does not specify **`1x` vs. `10x` probe ratio** at `AMP`. On 8-bit bench oscilloscopes (GDS-1072A-U / Rigol DS1052E), a `10x` probe multiplies the scope's own frontend/quantization noise by `10x` and can easily add tens of `mVpp` to auto-`Vpp` readings. Because `AMP` has only `~4.5 kOhm` source impedance, a `1x` probe (`1 MOhm || ~80-100 pF`) causes negligible loading below `500 Hz` while cutting scope-induced noise by `10x`.

### 4. Plausibility of separating the `30 mVpp` burst (`T04 / T06`)
- **Simulated / Calculated:** `30 mVpp` HOT yields `265 mVpp` (`~94 mV RMS`) at `AMP`. Against the calculated intrinsic noise floor (`< 1 mV RMS`), SNR exceeds `40 dB` — separation is huge.
- **Against Reported historical floor:** Against the discarded board's `120-200 mVpp` fluctuating floor, margin is `< 2:1` in `Vpp`, which is marginal/unacceptable.
- **Missing evidence:** `T02` **AC RMS** (not only `Vpp`) measured with `Normal` acquisition, `1x` probe, shorted-probe reference floor, and a `20 ms/div` capture confirming whether residual noise is periodic at 50 Hz or broadband/quantization noise.

### 5. Rectifier / envelope stage (`QS + QRP/QRN + RENV/CENV`)
- **Recommendation:** Keep the existing `6T` rectifier/envelope topology as the default `R002` addition rather than redesigning it before `R001` passes.
- **Simulated** (`references/Prior_review.pdf` p. 4, full `emg_biceps.txt` replay on `6T`): reproduces all 9 bursts with `AMP = -655 to +324 mV` (`0.979 Vpp`), `RECT = 83-622 mV`, `ENV = 83-213 mV`, and typical burst rise `38.9 mV` (`~39 mV`). The peak near `0.21 V` matches the scale of Figure 1 in `references/EE302_2026_PROJECT.pdf` (`< 0.2 V`).
- **Risks to monitor in `R002`:**
  1. The `~39 mV` typical rise sits on a `~83 mV` DC pedestal set by `DBIA` (1N4148) biasing `QRP/QRN` (BC547C). Diode-to-transistor `V_F/V_BE` mismatch and temperature drift can shift that pedestal or create a small dead zone.
  2. `ENV` **must** be measured **DC-coupled** at `50-100 mV/div` (comparing each burst-center mean `ENV` to its own adjacent quiet `ENV` baseline). Always inspect `AMP` simultaneously so a 50 Hz hum burst is not mistaken for genuine EMG.
  3. Because `CB` and `QS` have comfortable headroom, if `R001` proves quiet (`< 10 mV RMS`), a moderate `R002` gain trim toward `1.5-2 Vpp` at `AMP` (also matching the brief's "1 V, 2 V, ..." wording) is a low-risk way to roughly double `ENV` excursion relative to baseline drift.

### 6. Safety and schedule boundary
- All work in `R001` remains strictly **generator-only**, with no people or skin electrodes connected to the unisolated breadboard, generator, or earth-referenced oscilloscope. A 9 V battery does **not** isolate the scope ground clip from protective earth.
- **Urgent course deadline:** Per `references/EE302_2026_PROJECT.pdf`, the demonstration (60% weight) begins Week 15 (4 January 2027 — 9 days from today) and the final IEEE-template report (10% weight, strict AI-detection penalty multipliers in Table II) is due 10 January 2027. Obtain instructor confirmation immediately on how live muscle-movement testing is to be performed safely (isolated lab scope, battery scope, approved isolator, or accepted playback substitute).

## Files and changes

**No active circuit, netlist, bench card, reference file, or `CURRENT.txt` pointer was changed.** This is a feedback-only review contribution packet:
- Added `contributions/20261226T143636Z-Antigravity-055ad4/REPORT.md` (this review).
- Metadata/receipt generated by `tools/handoff.py` (`entry.json`, `receipt.json`).

To revert: remove only this review folder if desired; `R001` and all prior records are untouched.

## Next action

### Top 3 ranked tests / actions (generator-only)
1. **Execute `R001` `T00-T06` plus a 60-second `T02a` scope-artifact control at `AMP` (highest priority; zero rewiring).**
   - In `T02a`, record `AC RMS` and `Vpp` with: (a) probe tip clipped directly to its own ground clip at board `0` (same `V/div`, timebase, `Normal` acquisition) in both `1x` and `10x` switch positions (matching scope setting), and (b) `T02` (`EP` grounded locally) measured with both `1x` and `10x` at `AMP`.
   - **Discriminating outcome:** If `T02` with `1x` drops sharply compared to `10x` or matches the shorted-probe floor, scope/probe noise dominated the historical floor. If `1x` still shows a clean 20 ms (50 Hz) wave `> 20 mV RMS` with `EP` grounded, board/ground/supply pickup dominates — disproving scope artifact and directing fixes to wiring, star grounding, and decoupling before adding any stages.
2. **Complete `T07` (`10 kOhm` / `47 kOhm` series loading) and resolve the instructor's live-demo isolation rule.**
   - Expected `AMP`: `~0.778 Vpp` at `10 kOhm` and `~0.540 Vpp` at `47 kOhm` (confirming the `~73 kOhm` input model).
   - Simultaneously confirm with the instructor what isolated measurement setup or playback substitute is approved for Week 15 (4 January 2027).
3. **Gate `R002` full-chain assembly (`QS + QRP/QRN + RENV/CENV`) on passing `T00-T06`.**
   - If `R001` quiet floor is `< 10 mV RMS`, add the rectifier/envelope stage (and optionally evaluate a moderate gain bump toward `1.5-2 Vpp` at `AMP` while checking clipping) and transfer the verified design to a compact soldered board (pertinex) before the demonstration.
   - Do **not** swap in the unbuffered `8T` differential pair; if a differential input is later justified by instructor-approved isolated electrode testing, buffer or bootstrap both legs to `>= 2 MOhm` first.

### Conflicts with prior reports
None. This review concurs with `20261226T142414Z-OpenAI-Codex-844f4c` on keeping `R001` active and deferring topology changes until generator-only measurements are recorded. It supplements `R001` with the intrinsic noise floor calculation, the missing `T02a` shorted-probe / `1x`-vs-`10x` artifact check, quantitative differential-replacement target specs, and `R002` rectifier headroom/visibility notes.

Signed-off-by: Antigravity | Gemini | 2026-12-26T14:37:23Z | 20261226T143636Z-Antigravity-055ad4
