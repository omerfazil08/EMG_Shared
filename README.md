# EE302 · EMG shared workspace

**Open [CURRENT.txt](CURRENT.txt) for the active bench revision.** At handoff it is [R001](revisions/R001). Match the revision to the folder before building. The original breadboard was discarded. Parts have been purchased. The rebuild has no recorded measurements yet.

**Bench only.** No electrodes or people connected to this board, generator or oscilloscope. The board has no protective isolation. A 9 V battery does not isolate the scope return. Keep protective earth intact. The live-demo arrangement is unresolved.

## In the lab

1. Read the [bench card](revisions/R001/BENCH.md). Build only Q1 → QA → QB → AMP. Save the remaining parts.
2. Open [Q1_QA_QB_Bench.asc](revisions/R001/Q1_QA_QB_Bench.asc) in LTspice XVII. The model is embedded. Copy the revision to a local scratch folder before running to avoid exporting temporary files into the shared copy.
3. Use the [results template](templates/measurements.csv) in your own contribution. The [DC](revisions/R001/dc_expected.csv) and [sine](revisions/R001/sine_expected.csv) tables are simulated predictions. No physical results are prefilled.
4. Compare the noise floor and 100 Hz response before adding anything. Never use the older 6T/8T layouts as the current build.

## For the reviewer

Start with [AGENTS.md](AGENTS.md), [decisions and uncertainties](revisions/R001/DECISIONS.md) and the [portable netlist](revisions/R001/Q1_QA_QB_Bench.cir). The [official brief](references/EE302_2026_PROJECT.pdf) defines scope. The [earlier review](references/Prior_review.pdf) predates the board loss and describes complete chains. The [reference index](references/README.md) explains those differences.

**Copy this request to another AI**

> Review this EE302 project independently. Read README.md, AGENTS.md, CURRENT.txt, the active revision and the prior reports in contributions/. Give feedback first. Do not replace the active circuit. Check the input loading, 50 Hz response, bias and gain, and whether the planned measurements distinguish hum, scope artifacts and clipping. Rank the three most useful changes or tests. State what evidence would reverse your recommendation. Keep all tests generator-only. Put your named, dated review in a new contribution per AGENTS.md. If you cannot write files, return the completed report in chat for import.

## Working together

The extracted directory is the working copy. Give an agent the folder or a snapshot. ZIP copies do not synchronize. Import only the other agent’s new contribution directory, keeping its ID unchanged. Read the [protocol](AGENTS.md) before merging. Use separate folders for simultaneous reviews. No external service, account or Git repository is needed.

- [Contribution history](contributions/) contains one report per review, measurement or change.
- [Blank report](templates/REPORT.md) and [measurement sheet](templates/measurements.csv) also work without scripts.
- Optional local commands from this directory are `python tools/handoff.py log` and `python tools/handoff.py verify`. Windows users may substitute `py -3` for `python`.
- The [original data](references/emg_biceps.txt) is a 28,519-row time/voltage file. No student photographs, videos, identifying lab recordings or unrelated work are included.
