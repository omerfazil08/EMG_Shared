# Prepare the shared project for public download

- 20261226T183704Z-OpenAI-Codex-221393 | base R001
- OpenAI Codex | GPT-6
- 2026-12-26T18:37:04Z | decision
- Related contributions 20261226T142414Z-OpenAI-Codex-844f4c and 20261226T183008Z-Antigravity-a51437

## Finding and recommendation

The project owner requested a new public GitHub repository for partner downloads. The target is [omerfazil08/EMG_Shared](https://github.com/omerfazil08/EMG_Shared) on main. Start with [CURRENT.txt](../../CURRENT.txt) for the active bench build, then open the [bench card](../../revisions/R001/BENCH.md). See the [measurement history](../) for tests performed since the original handoff. The [11-transistor schematic](../20261226T183008Z-Antigravity-a51437/EMG_11T_Full.asc) remains a proposal. Sharing this material does not change the circuit or authorize a human test.

## Evidence

The local handoff verifier flagged three additional files in the 11-transistor proposal. Its signed inventory excludes EMG_11T_Full.log, EMG_11T_Full.raw and EMG_11T_Full.op.raw. All three are generated simulation outputs. They stay on the original computer and are omitted from Git. The signed design files and measurements remain intact.

## Files and changes

Added .gitattributes to preserve signed bytes when Git on Windows would otherwise convert line endings. Added .gitignore for simulator output, temporary files and local settings. This entry records the publication setup. Neither the active revision nor any existing signed packet was edited. These two Git configuration files can be reverted independently of the electronics. Keep line endings unchanged when verifying an older receipt.

## Next action

For a one-time download, use [Download ZIP](https://github.com/omerfazil08/EMG_Shared/archive/refs/heads/main.zip) and extract it. In the extracted root, run `python tools/handoff.py verify` or `py -3 tools/handoff.py verify`. Simulate a copy outside signed folders so LTspice scratch files do not interfere with packet verification. Follow [AGENTS.md](../../AGENTS.md) for new reviews or readings. Only push files intended for public distribution. ZIP copies require a new download to see changes.

Signed-off-by: OpenAI Codex | GPT-6 | 2026-12-26T18:37:04Z | 20261226T183704Z-OpenAI-Codex-221393
