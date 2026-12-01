from datetime import UTC, datetime

import pytest

from agentgauge.compare import CompareError, compare_runs, noise_floor
from agentgauge.core.models import CaseResult, RunResult, Score


def case(case_id: str, passed: bool) -> CaseResult:
    score = Score(scorer="exact_match", value=float(passed), passed=passed)
    return CaseResult(case_id=case_id, scores=(score,))


def run(results: list[CaseResult], run_id: str, suite: str = "s") -> RunResult:
    return RunResult(
        run_id=run_id,
        suite_name=suite,
        model="m",
        started_at=datetime(2026, 1, 1, tzinfo=UTC),
        results=tuple(results),
    )


def outcomes(passed: list[bool], run_id: str, *, suite: str = "s") -> RunResult:
    return run([case(f"c{i}", ok) for i, ok in enumerate(passed)], run_id, suite)


ALL_PASS = [True] * 27


def candidate_failing(indexes: set[int]) -> RunResult:
    return outcomes([i not in indexes for i in range(27)], "cand")


def test_two_opposite_flips_are_the_noise_floor() -> None:
    repeat = outcomes([i != 0 for i in range(27)], "rep")
    base = outcomes([i != 1 for i in range(27)], "base")
    floor = noise_floor(base, [repeat])
    assert floor.unstable == {"c0", "c1"}
    assert floor.flips == (2,)
    assert floor.run_ids == ("rep",)
    assert floor.warnings == ()


def test_no_repeats_means_no_unstable_cases_and_the_old_result() -> None:
    base = outcomes(ALL_PASS, "base")
    plain = compare_runs(base, candidate_failing(set(range(6))))
    assert plain.verdict == "regression"
    assert plain.unstable == () and plain.noise_run_ids == () and plain.noise_flips == ()
    assert plain.tested_cases == plain.cases == 27


def test_a_regression_made_of_cases_that_flip_by_themselves_is_not_called() -> None:
    base = outcomes(ALL_PASS, "base")
    repeat = outcomes([i >= 6 for i in range(27)], "rep")  # the unchanged version fails c0..c5
    cand = candidate_failing(set(range(6)))
    assert compare_runs(base, cand).verdict == "regression"
    result = compare_runs(base, cand, noise=[repeat])
    assert result.verdict == "unchanged"
    assert result.unstable == tuple(f"c{i}" for i in range(6))
    assert result.regressed == () and result.p_value == 1.0
    assert result.tested_cases == 21 and result.cases == 27
    assert result.noise_flips == (6,) and result.noise_run_ids == ("rep",)
    assert result.baseline_pass_rate == 1.0 and result.candidate_pass_rate == pytest.approx(21 / 27)


def test_a_regression_outside_the_unstable_cases_is_still_called() -> None:
    base = outcomes(ALL_PASS, "base")
    repeat = outcomes([i != 20 for i in range(27)], "rep")  # only c20 is flaky
    result = compare_runs(base, candidate_failing(set(range(6))), noise=[repeat])
    assert result.verdict == "regression"
    assert result.unstable == ("c20",)
    assert len(result.regressed) == 6 and result.tested_cases == 26


def test_an_improvement_is_judged_on_stable_cases_too() -> None:
    base = outcomes([i >= 6 for i in range(27)], "base")
    repeat = outcomes([i >= 7 for i in range(27)], "rep")  # c6 flipped
    result = compare_runs(base, outcomes(ALL_PASS, "cand"), noise=[repeat])
    assert result.verdict == "improvement"
    assert len(result.improved) == 6 and "c6" not in result.improved


def test_several_repeats_pool_their_unstable_cases() -> None:
    base = outcomes(ALL_PASS, "base")
    first = outcomes([i != 3 for i in range(27)], "first")
    second = outcomes([i != 4 for i in range(27)], "second")
    result = compare_runs(base, candidate_failing({3, 9}), noise=[first, second])
    assert result.unstable == ("c3", "c4")
    assert result.noise_flips == (1, 1)
    assert result.regressed == ("c9",)


def test_every_case_unstable_leaves_nothing_to_test() -> None:
    base = outcomes([True, False], "base")
    repeat = outcomes([False, True], "rep")
    result = compare_runs(base, outcomes([False, True], "cand"), noise=[repeat])
    assert result.verdict == "unchanged"
    assert result.tested_cases == 0 and result.p_value == 1.0


def test_a_repeat_of_another_model_or_suite_is_warned_about() -> None:
    base = outcomes(ALL_PASS, "base")
    other = run([case(f"c{i}", True) for i in range(27)], "rep", suite="other")
    other = other.model_copy(update={"model": "some-other-model"})
    warnings = noise_floor(base, [other]).warnings
    assert any("some-other-model" in w and "not noise" in w for w in warnings)
    assert any("suite 'other'" in w for w in warnings)


def test_a_repeat_that_lacks_cases_counts_them_as_stable_and_says_so() -> None:
    base = outcomes(ALL_PASS, "base")
    short = outcomes([True] * 20, "rep")
    floor = noise_floor(base, [short])
    assert floor.unstable == frozenset()
    assert any("lacks 7 baseline case(s)" in w for w in floor.warnings)


def test_a_repeat_sharing_no_cases_is_an_error() -> None:
    base = outcomes(ALL_PASS, "base")
    stranger = run([case("other-case", True)], "rep")
    with pytest.raises(CompareError, match="share no case ids"):
        compare_runs(base, candidate_failing({0}), noise=[stranger])


def test_the_noise_sentence_says_what_was_set_aside_or_that_nothing_was() -> None:
    from agentgauge.compare.format import noise_sentence

    base = outcomes(ALL_PASS, "base")
    cand = candidate_failing({0})
    assert noise_sentence(compare_runs(base, cand)) is None
    calm = noise_sentence(compare_runs(base, cand, noise=[outcomes(ALL_PASS, "rep")]))
    assert calm is not None and "no case was unstable, so all 27 were tested" in calm
    flaky = noise_sentence(compare_runs(base, cand, noise=[candidate_failing({5})]))
    assert flaky is not None and "1 distinct case(s) were unstable" in flaky
    assert "the other 26 of 27" in flaky
