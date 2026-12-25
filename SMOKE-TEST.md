# SMOKE TEST — Town Crier, real runs, 2026-12-25

Every output below is pasted from an actual run of `towncrier.py` on the day it was built. Nothing is mocked. The announcement and targets are invented examples.

## Run 1 — sheet prepared for three targets, fitted where capped (exit 0)

```
TOWN CRIER - one announcement, every platform, human pace
09:00  Town Square    ready, 305 characters
09:20  Notice Board   ready, 116 characters (fitted: cut at a word boundary) (hashtags trimmed to this target's cap)
09:40  Church Door    ready, 36 characters (fitted: cut at a word boundary) (hashtags trimmed to this target's cap)
crier sheet written to sample-sheet.md (nothing was posted)
RESULT: sheet ready for every target - post them at the times shown
```

Exit code: 0

## Run 2 — announcement file missing: NOT-RUN (exit 2)

```
TOWN CRIER - one announcement, every platform
NOT-RUN: could not read the announcement or the targets ([Errno 2] No such file or directory: 'missing.txt')
RESULT: NOT-RUN - a checker measuring nothing proves nothing
```

Exit code: 2

## Notes from the build

- Fitting cuts at a word boundary, never mid-word, and the sheet says when it cut; hashtags are trimmed to each target's cap, never silently.
- The crier sheet from Run 1 (sample-sheet.md) is kept in this folder. The Crier prepares and schedules; it never posts.
