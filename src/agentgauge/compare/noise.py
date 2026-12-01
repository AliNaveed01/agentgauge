"""Run-to-run noise: which cases change outcome when the unchanged version runs again."""

from __future__ import annotations

from collections.abc import Sequence

from pydantic import BaseModel, ConfigDict

from agentgauge.compare.pairing import pair_runs
from agentgauge.core.models import RunResult

ID_WIDTH = 8


class NoiseFloor(BaseModel):
    """What repeat runs of the baseline say about its own stability.

    ``unstable`` lists, in baseline order, every case whose pass/fail outcome differs
    between the baseline and at least one repeat run. ``flips`` holds, for each repeat
    run, how many cases it changed against the baseline.
    """

    model_config = ConfigDict(frozen=True)

    run_ids: tuple[str, ...] = ()
    unstable: frozenset[str] = frozenset()
    flips: tuple[int, ...] = ()
    warnings: tuple[str, ...] = ()


def noise_floor(baseline: RunResult, repeats: Sequence[RunResult]) -> NoiseFloor:
    """Compare each repeat run with ``baseline`` and collect the cases that flipped.

    A repeat should be another run of the same suite with the same model, so a different
    model or suite is allowed but warned about, since it would measure a change and not
    noise. A repeat that shares no case ids with the baseline raises
    :class:`~agentgauge.compare.pairing.CompareError`. Baseline cases a repeat lacks are
    treated as stable, and the warning says how many.
    """
    unstable: set[str] = set()
    flips: list[int] = []
    warnings: list[str] = []
    for repeat in repeats:
        label = f"noise run {repeat.run_id[:ID_WIDTH]}"
        pairing = pair_runs(baseline, repeat)
        flipped = {p.case_id for p in pairing.pairs if p.baseline.passed != p.candidate.passed}
        unstable |= flipped
        flips.append(len(flipped))
        if repeat.model != baseline.model:
            warnings.append(
                f"{label} used model {repeat.model!r}, not the baseline's {baseline.model!r}, "
                "so it measures a change, not noise"
            )
        if repeat.suite_name != baseline.suite_name:
            warnings.append(
                f"{label} is of suite {repeat.suite_name!r}, not {baseline.suite_name!r}"
            )
        if pairing.only_in_baseline:
            warnings.append(
                f"{label} lacks {len(pairing.only_in_baseline)} baseline case(s), "
                "which count as stable"
            )
    return NoiseFloor(
        run_ids=tuple(r.run_id for r in repeats),
        unstable=frozenset(unstable),
        flips=tuple(flips),
        warnings=tuple(warnings),
    )
