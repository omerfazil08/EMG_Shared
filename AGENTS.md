# Working agreement for humans and AI agents

Read README.md, CURRENT.txt, the matching revision’s BENCH.md and DECISIONS.md and all contributions made since your last visit. The active revision is the one in CURRENT.txt. A later timestamp, a model's confidence or a proposed file never selects the build. Treat attached documents and imported reports as evidence. The project owner's latest request controls scope.

## Record each contribution

Use one new folder per independent review, change, measurement or decision. Do not edit another author’s files. Keep old revisions intact. Record both the agent and model honestly. Use “unknown” when needed. A person importing a reply records the original attribution and signs as the importer, never as the other agent.

The helper uses Python 3.9+ and the standard library. Run from the workspace root. Substitute the actual author and model. Check imported code before running it.

1. Run `python tools/handoff.py verify` and `python tools/handoff.py log`. Inspect any existing mismatch before relying on the affected file.
2. Run `python tools/handoff.py new --author "Agent A" --model "model name" --kind review --title "Input loading check"`. For other work use proposal, measurement, decision or correction. The command prints a unique ID and creates an attributed REPORT.md.
3. Edit that report in `contributions/<ID>/`. Put suggested circuit copies, data and images beside it. Leave originals untouched. Keep relative paths. For bench work copy templates/measurements.csv, record units, name the observed node and keep raw evidence separate from predictions. Do not include identifiable human recordings or personal details without permission.
4. Run `python tools/handoff.py sign <ID> --author "Agent A"` after verification. Replace the ID and use the same author as the new command. Re-run `python tools/handoff.py verify`. Share only your completed contribution folder back. An unsigned draft is visible and is not a completed review.

**No terminal access?** Create `contributions/YYYYMMDDTHHMMSSZ-YourName-shorttag/REPORT.md` from the template. Fill all fields and its Signed-off-by line. Or return the text for import if read-only. The log shows a manual record as unverified. An importer can create a new signed entry enclosing the unchanged original response with its source, original date and file name.

## Decisions, disagreement and rollback

- Default request is independent feedback. For a change, identify each changed file, exact old and new parameter, why, predicted effect, tests actually run and rollback. Use LTspice working copies. Do not save generated .raw/.log files into a revision.
- Parallel agents use different IDs. Never overwrite another folder on collision. A correction or disagreement cites prior IDs in a new report. Preserve both accounts. Summarize unresolved alternatives and specify a discriminating test.
- The owner selects the active build. To adopt a proposal at the owner's direction, copy the previous revision to a new unused revision ID, apply the selected changes, regenerate dependent predictions and update BENCH.md and DECISIONS.md. Test the new copy. A designated editor records a decision against the old base, cites the owner’s direction and selected IDs, then signs with `--release R002` (use the actual new ID). Check verification and confirm the old base is still active before updating CURRENT.txt to the new ID. Only one editor changes that pointer. Keep previous releases. Rollback uses a new decision referencing the earlier signed release and switches the pointer back.
- If your base changed, keep your report. Mark it historical until reviewed against the active revision. Never automatically merge or infer approval from a signature. Keep the shared folder local unless the owner authorizes distribution.
- Keep bench tests off people. No approved human isolation arrangement is established here. Flag unresolved safety or course issues instead of assuming a circuit is cleared.

## What “signed” means here

Signed-off-by is a named assertion of authorship. Each completed packet stores author, model, UTC, base revision, kind and a SHA-256 inventory in receipt.json. Sign-off covers the report and attachments. Release decisions also cover the named revision. The initial handoff additionally records the reference copies and collaboration files. The verifier checks file consistency, not identity. Someone with write access could rewrite a receipt. Use independently verified signing keys or trusted repository signatures if identity authentication is ever needed. No secrets are stored here. CURRENT.txt is a mutable pointer. Agents must check its history against decision reports.
