# Tests

A before and after test for write-document. It needs `claude` (Claude Code CLI) and Python 3.

## Files

| Path | Content |
|---|---|
| `samples/*.md` | Three verbose sample documents: status update, proposal, design doc |
| `samples/*.facts` | 7 must-keep facts for each sample, one per line |
| `bin/rewrite.sh` | Rewrites one sample with a given copy of the skills |
| `bin/survive.sh` | Asks a fresh model "What was this doc about?", then has a judge mark each fact KEPT, BLURRED or DROPPED |
| `bin/score.sh` | Runs `survive.sh` on all 3 samples, open and 3-bullet questions, 2 runs each |
| `results/` | The last run: before and after documents, and judge scores |
| `RESULTS.md` | What the last run showed |
| `BEFORE-AFTER.md` | One status update in three versions, side by side |

## Run

1. Make a work folder: `export WD_EVAL=/tmp/wd-eval`, then copy `samples/*` to `$WD_EVAL/inputs/` and `bin/` to `$WD_EVAL/bin/`.
2. Put a copy of the skills to test in a folder, for example `git archive main skills | tar -x -C $WD_EVAL/before`.
3. Rewrite each sample: `$WD_EVAL/bin/rewrite.sh $WD_EVAL/before before status` (also `proposal` and `design`).
4. Score: `$WD_EVAL/bin/score.sh before`.
5. Repeat steps 2 to 4 with the branch you want to compare, then compare the SCORE lines.

`rewrite.sh` runs `claude -p` with `--permission-mode bypassPermissions` inside `$WD_EVAL` only. Read it before you run it.

For a single document, `skills/write-document/scripts/summary_test.py` does the same check by hand: `extract` lists candidate facts, `prompt` prints the summary prompt, `compare` checks a summary against the facts.
