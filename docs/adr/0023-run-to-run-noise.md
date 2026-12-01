# 23. Judge a change against run-to-run noise

Date: 2026-12-01

## Status

Accepted. Adds an opt-in to the comparison rule of [ADR 0017](0017-regression-comparison.md); without it nothing changes, so [ADR 0022](0022-one-point-zero-stability.md) is respected.

## Context

An agent run twice with the same prompt does not always pass the same cases. A user reported 27 cases where two flipped in opposite directions between two runs of the unchanged version, with the pass count unchanged. The McNemar test already treats that correctly for the pair, which gives p = 1, but it has no idea how much the unchanged version moves on its own. When a model is swapped, a case that flips is either caused by the swap or by the noise, and the comparison could not tell which. Two runs of the same version could be compared by hand, but nothing used the answer.

## Decision

- **`compare` and `report` take `--noise RUN`**, repeatable. Each is a repeat run of the unchanged baseline, made with the same command that made the baseline.
- **A case is unstable** when its pass/fail outcome differs between the baseline and any noise run.
- **Unstable cases are left out of the test.** The exact McNemar test, the Regressed and Improved lists and the drop the verdict reads use the stable cases only. The unstable cases are listed under their own heading, with the number of cases tested, so nothing is hidden.
- **The pass rates and their interval still cover every case**, because they describe what the runs did. Only the verdict looks at the stable cases.
- **The report states the noise floor**: how many cases each repeat flipped against the baseline.
- **A noise run of another model or suite is allowed, with a warning**, since it then measures a change and not noise. A noise run sharing no case with the baseline is an error (exit 2). Baseline cases a noise run lacks count as stable, and a warning says how many.
- **Without `--noise` the result is the same as before**, to the digit.

## Consequences

- **Power is traded for fewer false alarms.** Every unstable case is a case the test no longer sees. With a small suite and a flaky agent, "No significant change" can mean most of the suite was set aside; the report prints the tested count next to the p-value for that reason.
- **A case the change really broke can be missed** if it was already flaky. That case is listed as unstable, so a reader sees it, but it does not count towards a regression. One repeat finds only the cases that happened to flip in that repeat, so more repeats find more.
- **It does not turn a weak suite into a strong one.** It stops a regression being called from cases that move on their own; it does not add evidence.
- Storing the repeat as a run, and not as a field on the baseline, keeps the schema unchanged and lets any two stored runs serve as noise.
- A per-case pass rate over many repeats, and a run command that makes the repeats, are not part of this decision and can be added later without changing it.
