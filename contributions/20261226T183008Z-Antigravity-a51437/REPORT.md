# Complete 11T dual-supply high-Zin EMG circuit proposal

- 20261226T183008Z-Antigravity-a51437 | base R001
- Antigravity | Gemini
- 2026-12-26T18:30:08Z | proposal
- Related contributions: 20261226T142414Z-OpenAI-Codex-844f4c, 20261226T143636Z-Antigravity-055ad4, 20261226T150540Z-OpenAI-Codex-78460f

## Finding and recommendation

**Proposal:** Replace the single-ended `6T` (`R001` core) and the `75 kOhm`-loaded `8T` designs with a complete, end-to-end, all-transistor **11-transistor `±9 V` dual-supply EMG readout (`EMG_11T_Full`)** built using **100% single standard components already in the owner's kit** (zero series resistor stacks, zero parallel capacitor combinations, zero ICs).

**Why this circuit fixes the project's real bottlenecks:**
1. **High input impedance (`955.1 kOhm` at 50 Hz — 13x higher than `6T`/`8T`'s `73 kOhm`):** Dedicated emitter-follower buffers (`Q1P, Q1N`) with `1 MOhm` base return resistors eliminate the `75 kOhm` bias divider flaw that broke `8T` under unequal source impedances.
2. **8.2x better imbalanced 50 Hz rejection than `8T`:** In the identical `100 mVpp, 50 Hz` common-mode stress test (`1 kOhm` vs. `2 kOhm`), residual `AMP` drops from **`873 mVpp`** (`8T`) to **`106.3 mVpp`** (`EMG_11T_Full`).
3. **Volt-level output & ~2x stronger envelope (`ENV`):** Total midband gain is **`1,367.3 V/V`** over **`22.2–439.9 Hz`**. Full `emg_biceps.txt` replay yields **`1,609 mVpp` at `AMP`** (zero clipping) and **`75.8 mV` typical `ENV` rise** (`74.4–311.0 mV` total swing), nearly **2x `6T`'s `38.9 mV`** and **>2x `8T`'s `34.8 mV`**.
4. **Harder to miswire:** Every emitter degeneration resistor (`RDP, RDN, REUA, REUB`) is `220 Ohm`, every collector load in Stages 2–3 (`RCP, RCN, RCA, RCB`) is `4.7 kOhm`, and `CHP` is a single `330 nF` film capacitor.
5. **Matched `V_BE` rectifier bias (`QBIAS`):** A diode-connected `BC547C` replaces `1N4148` (`DBIA`) to track `QRP/QRN` `V_BE` over temperature while keeping a small Class-AB pedestal (`74.2 mV`) so weak EMG bursts are not lost in a dead zone.

**Uncertainty and scope boundary:** All metrics below are **LTspice XVII simulations** using the NXP `BC547C` and OnSemi `1N4148` models from `references/comparisons/T6_models.lib`. Physical breadboard performance, actual `β` matching, stray capacitance, and pickup have not yet been measured on `EMG_11T_Full`. **`CURRENT.txt` remains `R001`** until the owner chooses to adopt this proposal as a new release (`R002`). Bench testing remains strictly **generator-only**; no person or electrode should be connected to an unisolated board or mains-earthed oscilloscope until the instructor approves an isolated acquisition arrangement.

## Evidence

### 1. Simulation summary (`EMG_11T_Full`, LTspice XVII, `T6_BC547C` / `T6_1N4148`)

Reproduced in scratch from `EMG_11T_Full.cir` and verified via LTspice netlist extraction from `EMG_11T_Full.asc` (`Direct Newton iteration for .op point succeeded`, `tranpoints = 60018`, `accept = 60018`, `rejected = 0`).

| Metric | `EMG_11T_Full` (Simulated) | Prior `6T` / `8T` (`Prior_review.pdf`) |
|---|---|---|
| Supply rails & DC current | `±9 V` (`I+ = 3.92 mA`, `I− = 1.90 mA`) | `+9 V` single |
| Midband peak gain | `1,367.3 V/V` (`62.72 dB` @ `97.5 Hz`) | `828` (`6T`) / `758` (`8T`) @ `100 Hz` |
| Gain @ `50 Hz` / `100 Hz` | `1,294.1` / `1,367.3 V/V` | `786/828` (`6T`), `732/758` (`8T`) |
| Stage gains @ `100 Hz` | `diff(CN) = 6.55`, `QA = 14.15`, `QB = 15.46` | Single-ended `6T` |
| `−3 dB` passband | **`22.24 – 439.9 Hz`** | `22–443 Hz` (`6T`) / `20–437 Hz` (`8T`) |
| `Z_in(50 Hz)` per leg | **`955.1 kOhm`** | `~73–75 kOhm` |
| Balanced `50 Hz` CMRR (`1k/1k`) | **`73.56 dB`** (`CM gain = 0.272 V/V`) | `~61 dB` (`8T`) |
| `100 mVpp 50 Hz` CM, `RSN = 1 kOhm` | `AMP = 27.1 mVpp`, `ENV = 75.5 mV` | `8T`: `63 mVpp`, `89 mV` |
| `100 mVpp 50 Hz` CM, `RSN = 2 kOhm` | **`AMP = 106.3 mVpp`**, `ENV = 89.1 mV` | `8T`: **`873 mVpp`**, `335 mV` (**8.2x worse**) |
| `100 mVpp 50 Hz` CM, `RSN = 5 kOhm` | **`AMP = 505.0 mVpp`**, `ENV = 204.6 mV` | `8T`: **`3,500 mVpp`**, `1,250 mV` (**6.9x worse**) |
| `1.0 mVpp 100 Hz` diff sine | `CN = 6.55 mVpp`, `CA = 88.6 mVpp`, `AMP = 1,364.9 mVpp` (`−686` to `+679 mV`), `RECT = 369–654 mV`, `ENV = 492.4 mV` (`7.7 mVpp` ripple) | — |
| `0.3 mVpp 100 Hz` diff sine | `AMP = 410.1 mVpp` (`−205` to `+205 mV`), `RECT = 133–217 mV`, `ENV = 174.9 mV` (`2.1 mVpp` ripple) | — |
| 2:1 `β`-mismatch (`300/600`, `350/550`) | `CP = 7.04 V`, `CN = 6.53 V`, `CA/CB = 5.24 V`, `RECT/ENV = 74.2 mV`, `g100 = 1,363.9 V/V`, `CMRR(50 Hz) = 69.9 dB` | — |
| Full `emg_biceps.txt` (`t >= 0.5 s`) | `AMP = −1,093 to +515 mV` (`1,609 mVpp`), `CB = 4.14–5.74 V` (unclipped), `RECT = 74.3–1,021.0 mV`, `ENV = 74.4–311.0 mV` | `6T`: `AMP = 979 mVpp`, `ENV = 83–213 mV`; `8T`: `895 mVpp`, `83–201 mV` |
| Typical `ENV` burst rise (250 ms medians) | **`75.8 mV`** (`quiet = 75.2 mV`, `n=52`; `active = 151.0 mV`, `n=30`) | `6T`: `38.9 mV`; `8T`: `34.8 mV` |

### 2. Bill of materials (100% single parts from existing kit + `1 MOhm`)

| Part | Value | Qty used | Kit stock | Designators |
|---|---|---|---|---|
| NPN transistor | `BC547C` (TO-92, `C-B-E`) | **11** | 12 | `Q1P, Q1N, QDP, QDN, QTAIL, QA, QB, QS, QBIAS, QRP, QRN` |
| Signal diode | `1N4148` | **2** | 6 | `DT1, DT2` |
| Resistor | `1 MOhm` | **2** | on hand | `RBP1, RBN1` |
| Resistor | `150 kOhm` | **4** | 8 | `RDIFFP, RDIFFN, RST, RBIA` |
| Resistor | `100 kOhm` | **7** | 8 | `RE1P, RE1N, RBTA, RBTB, RMON, RBRP, RBRN` |
| Resistor | `68 kOhm` | **1** | 2 | `RSB` |
| Resistor | `22 kOhm` | **2** | 4 | `RBBA, RBBB` |
| Resistor | `10 kOhm` | **2** | 4 | `RTBIAS, RRECT` |
| Resistor | `4.7 kOhm` | **4** | 5 | `RCP, RCN, RCA, RCB` |
| Resistor | `3.3 kOhm` | **1** | 2 | `RENV` |
| Resistor | `2.2 kOhm` | **2** | 6 | `RSC, RSE` |
| Resistor | `1 kOhm` | **2** | 10 | `REBA, REBB` (+2 optional source resistors for bench divider) |
| Resistor | `560 Ohm` | **1** | 4 | `RTAIL` |
| Resistor | `220 Ohm` | **4** | 4 | `RDP, RDN, REUA, REUB` |
| Capacitor | `100 nF` | **5** | 10 | `CLP, CD1P, CD2P, CD1N, CD2N` |
| Capacitor | `330 nF` (film) | **1** | 2 | `CHP` |
| Capacitor | `1 uF` (film preferred) | **3** | 4 | `CINP, CINN, CMON` |
| Capacitor | `2.2 uF` | **6** | 6 | `CBUFP, CBUFN, CAB, CSPLIT, CRP, CRN` |
| Capacitor | `10 uF` (elec.) | **1** | 6 | `CENV` |
| Capacitor | `47 uF` (elec.) | **2** | 3 | `CBULKP, CBULKN` |
| Capacitor | `470 uF` (elec.) | **2** | 4 | `CEA, CEB` |
| Power | `9 V` battery | **2** | 2 | `V_POS` (`+9V` to `0`), `V_NEG` (`0` to `−9V`) |

### 3. Complete pin-by-pin wiring table

| Block | Component | Pin 1 | Pin 2 | Pin 3 (for BJT) |
|---|---|---|---|---|
| Power | `V_POS` | `VCC (+9V)` | `0 (GND)` | — |
| Power | `V_NEG` | `0 (GND)` | `VEE (−9V)` | — |
| Power | `CBULKP`, `CD1P`, `CD2P` | `VCC` | `0` | — |
| Power | `CBULKN`, `CD1N`, `CD2N` | `0` | `VEE` | — |
| Stage 1 (P) | `CINP` / `RBP1` | `INP` / `BP1` | `BP1` / `0` | — |
| Stage 1 (P) | `Q1P` (C, B, E) / `RE1P` | `VCC` / `EP1` | `BP1` / `VEE` | `EP1` |
| Stage 1 (P) | `CBUFP` / `RDIFFP` | `EP1` / `BDP` | `BDP` / `0` | — |
| Stage 1 (N) | `CINN` / `RBN1` | `INN` / `BN1` | `BN1` / `0` | — |
| Stage 1 (N) | `Q1N` (C, B, E) / `RE1N` | `VCC` / `EN1` | `BN1` / `VEE` | `EN1` |
| Stage 1 (N) | `CBUFN` / `RDIFFN` | `EN1` / `BDN` | `BDN` / `0` | — |
| Stage 2 (Tail) | `RTBIAS` / `DT1` (A,K) / `DT2` (A,K) | `0` / `TB` / `TD` | `TB` / `TD` / `VEE` | — |
| Stage 2 (Tail) | `QTAIL` (C, B, E) / `RTAIL` | `TAIL` / `TE` | `TB` / `VEE` | `TE` |
| Stage 2 (Diff P) | `QDP` (C, B, E) / `RCP` / `RDP` | `CP` / `VCC` / `DP` | `BDP` / `CP` / `TAIL` | `DP` |
| Stage 2 (Diff N) | `QDN` (C, B, E) / `RCN` / `RDN` | `CN` / `VCC` / `DN` | `BDN` / `CN` / `TAIL` | `DN` |
| Stage 3 (HPF/A) | `CHP` / `RBTA` / `RBBA` | `CN` / `VCC` / `BA` | `BA` / `BA` / `0` | — |
| Stage 3 (A) | `QA` (C, B, E) / `RCA` | `CA` / `VCC` | `BA` / `CA` | `EA` |
| Stage 3 (A) | `REUA` / `REBA` / `CEA` | `EA` / `EBA` / `EBA` | `EBA` / `0` / `0` | — |
| Stage 3 (B) | `CAB` / `RBTB` / `RBBB` | `CA` / `VCC` / `BB` | `BB` / `BB` / `0` | — |
| Stage 3 (B) | `QB` (C, B, E) / `RCB` | `CB` / `VCC` | `BB` / `CB` | `EB` |
| Stage 3 (B) | `REUB` / `REBB` / `CEB` | `EB` / `EBB` / `EBB` | `EBB` / `0` / `0` | — |
| Stage 3 (LPF/Mon) | `CLP` / `CMON` / `RMON` | `CB` / `CB` / `AMP` | `0` / `AMP` / `0` | — |
| Stage 4 (Split) | `CSPLIT` / `RST` / `RSB` | `CB` / `VCC` / `BS` | `BS` / `BS` / `0` | — |
| Stage 4 (Split) | `QS` (C, B, E) / `RSC` / `RSE` | `SC` / `VCC` / `SE` | `BS` / `SC` / `0` | `SE` |
| Stage 4 (Bias) | `RBIA` / `QBIAS` (C, B, E) | `VCC` / `BIAS` | `BIAS` / `BIAS` | `0` |
| Stage 4 (Rect) | `CRP` / `CRN` / `RBRP` / `RBRN` | `SC` / `SE` / `BRP` / `BRN` | `BRP` / `BRN` / `BIAS` / `BIAS` | — |
| Stage 4 (Rect) | `QRP` / `QRN` (C, B, E) / `RRECT` | `VCC` / `VCC` / `RECT` | `BRP` / `BRN` / `0` | `RECT` |
| Stage 4 (Env) | `RENV` / `CENV` | `RECT` / `ENV` | `ENV` / `0` | — |

### 4. Capacitor polarity table (if using electrolytic)

| Capacitor | Value | Positive (`+`) | Negative (`−`, stripe) |
|---|---|---|---|
| `CBULKP` | `47 uF` | `VCC (+9V)` | `0 (GND)` |
| `CBULKN` | `47 uF` | `0 (GND)` | `VEE (−9V)` |
| `CINP`, `CINN` | `1 uF` | Film nonpolar (or `+` to `INP/INN` since `BP1/BN1 ≈ −0.16 V`) | Other side |
| `CBUFP`, `CBUFN` | `2.2 uF` | **`BDP` / `BDN`** (`−0.14 V`) | **`EP1` / `EN1`** (`−0.71 V`) |
| `CHP` | `330 nF` | Nonpolar film | Nonpolar film |
| `CEA`, `CEB` | `470 uF` | `EBA` / `EBB` (`+0.80 V`) | `0 (GND)` |
| `CAB` | `2.2 uF` | `CA` (`+5.24 V`) | `BB` (`+1.59 V`) |
| `CMON` | `1 uF` | `CB` (`+5.24 V`) | `AMP` (`0 V`) |
| `CSPLIT` | `2.2 uF` | `CB` (`+5.24 V`) | `BS` (`+2.72 V`) |
| `CRP` | `2.2 uF` | `SC` (`+6.91 V`) | `BRP` (`+0.55 V`) |
| `CRN` | `2.2 uF` | `SE` (`+2.10 V`) | `BRN` (`+0.55 V`) |
| `CENV` | `10 uF` | `ENV` (`+0.074 V` to `+0.31 V`) | `0 (GND)` |
| `CLP, CD1P/N, CD2P/N` | `100 nF` | Ceramic nonpolar | Ceramic nonpolar |

## Files and changes

**`CURRENT.txt` and `revisions/R001/` were NOT modified.** This contribution proposes a complete replacement candidate:
- `EMG_11T_Full.asc`: Self-contained LTspice XVII schematic (embedded `T6_BC547C` and `T6_1N4148` models, stage-boxed, labeled test points, default `1 mVpp 100 Hz` differential bench source).
- `EMG_11T_Full.cir`: Portable plain-text LTspice netlist.
- `dc_expected.csv`: Nominal DC operating-point table for all 35 nodes.

To revert: ignore this proposal and keep `CURRENT.txt` at `R001`. No `.raw`, `.log`, or `.net` scratch files are stored in `EMG_Shared`.

## Next action

1. **Generator-only DC check first:** Assemble `EMG_11T_Full` with power off (verify `VCC = +9 V`, `0 = GND`, `VEE = −9 V` continuity and `BC547C` pinout `C-B-E` flat face toward you). Ground `INP` and `INN` to `0`, power up (current-limited to `20 mA` if on bench supplies, or fresh dual `9 V` batteries), wait 5 s, and compare every node to `dc_expected.csv`.
   - **Stop condition:** If any stage collector sits near `VCC`, `0`, or `VEE` (`> 0.5 V` off target), power down and check that stage's rail connection and resistor color codes before applying AC drive.
2. **AC & scope verification (generator-only):** Apply `100 mVpp, 100 Hz` through a `100 kOhm / 1 kOhm` divider (`~1 mVpp` differential across `INP/INN`, `1x` probe at `AMP` and `ENV` DC-coupled). Expect `AMP ≈ 1.36 Vpp` unclipped and `ENV ≈ 0.49 V DC`. Also verify `ENV` burst response with DC coupling at `50–100 mV/div` and `Normal` acquisition.
3. **Demo safety:** Before any live muscle demonstration (Week 15, 4 January 2027), confirm with the instructor how to observe every stage with approved electrical isolation (do not connect a person directly to an unisolated breadboard and mains-earthed oscilloscope).

### Conflicts with prior reports
No file or integrity conflict. This proposal supersedes the `R001` single-ended `Q1 -> QA -> QB` incremental strategy at the owner's request (26 Dec 2026) to provide a complete, verified, end-to-end schematic in one shot; adoption into `CURRENT.txt` as `R002` remains the owner's decision per `AGENTS.md`.

Signed-off-by: Antigravity | Gemini | 2026-12-26T18:31:01Z | 20261226T183008Z-Antigravity-a51437
