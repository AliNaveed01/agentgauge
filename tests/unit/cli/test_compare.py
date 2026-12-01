import json
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Any

import typer.main
from typer.testing import CliRunner

from agentgauge.cli import app
from agentgauge.core import CaseResult, RunResult, Score
from agentgauge.storage import RunStore

runner = CliRunner(env={"COLUMNS": "200"})
T0 = datetime(2026, 11, 3, 12, 0, tzinfo=UTC)


def make_run(
    run_id: str, passes: list[bool], *, minutes: int = 0, suite: str = "demo"
) -> RunResult:
    results = tuple(
        CaseResult(
            case_id=f"c{i}",
            scores=(Score(scorer="exact_match", value=float(ok), passed=ok),),
            latency_ms=5.0,
        )
        for i, ok in enumerate(passes)
    )
    return RunResult(
        run_id=run_id,
        suite_name=suite,
        model="m",
        started_at=T0 + timedelta(minutes=minutes),
        finished_at=T0 + timedelta(minutes=minutes, seconds=1),
        results=results,
    )


def store_runs(tmp_path: Path, *runs: RunResult) -> Path:
    db = tmp_path / "runs.db"
    with RunStore(db) as store:
        for run in runs:
            store.save_run(run)
    return db


GOOD = [True] * 30
BAD = [False] * 10 + [True] * 20


def test_a_significant_regression_exits_1(tmp_path: Path) -> None:
    db = store_runs(tmp_path, make_run("aaaa1111", GOOD), make_run("bbbb2222", BAD, minutes=5))
    result = runner.invoke(app, ["compare", "aaaa", "bbbb", "--db", str(db)])
    assert result.exit_code == 1, result.output
    assert "REGRESSION" in result.output and "Regressed (10)" in result.output


def test_no_significant_change_and_improvements_exit_0(tmp_path: Path) -> None:
    db = store_runs(
        tmp_path,
        make_run("aaaa1111", GOOD),
        make_run("bbbb2222", GOOD, minutes=5),
        make_run("cccc3333", BAD, minutes=1),
    )
    same = runner.invoke(app, ["compare", "aaaa", "bbbb", "--db", str(db)])
    assert same.exit_code == 0 and "No significant change" in same.output
    better = runner.invoke(app, ["compare", "cccc", "aaaa", "--db", str(db)])
    assert better.exit_code == 0 and "Improvement" in better.output


def test_latest_and_previous_pick_runs_by_time(tmp_path: Path) -> None:
    db = store_runs(
        tmp_path,
        make_run("aaaa1111", GOOD, minutes=0),
        make_run("bbbb2222", BAD, minutes=5),
        make_run("zzzz9999", GOOD, minutes=9, suite="other"),
    )
    plain = runner.invoke(app, ["compare", "previous", "latest", "--db", str(db)])
    assert plain.exit_code == 0 and "other" in plain.output  # compared bbbb with zzzz: a gain
    scoped = runner.invoke(
        app,
        ["compare", "previous", "latest", "--suite", "demo", "--db", str(db), "--format", "json"],
    )
    assert scoped.exit_code == 1
    assert json.loads(scoped.output)["baseline_id"] == "aaaa1111"


def test_max_drop_and_alpha_change_the_verdict(tmp_path: Path) -> None:
    db = store_runs(tmp_path, make_run("aaaa1111", GOOD), make_run("bbbb2222", BAD, minutes=5))
    tolerated = runner.invoke(
        app, ["compare", "aaaa", "bbbb", "--db", str(db), "--max-drop", "0.5"]
    )
    assert tolerated.exit_code == 0
    strict = runner.invoke(app, ["compare", "aaaa", "bbbb", "--db", str(db), "--alpha", "0.001"])
    assert strict.exit_code == 0  # p = 0.00195


def test_markdown_and_json_go_to_stdout_or_a_file(tmp_path: Path) -> None:
    db = store_runs(tmp_path, make_run("aaaa1111", GOOD), make_run("bbbb2222", BAD, minutes=5))
    md = runner.invoke(app, ["compare", "aaaa", "bbbb", "--db", str(db), "--format", "markdown"])
    assert md.exit_code == 1 and md.output.startswith("### agentgauge: REGRESSION")
    target = tmp_path / "out" / "summary.md"
    filed = runner.invoke(
        app,
        [
            "compare",
            "aaaa",
            "bbbb",
            "--db",
            str(db),
            "--format",
            "markdown",
            "--output",
            str(target),
        ],
    )
    assert filed.exit_code == 1 and "regression: wrote" in filed.output
    assert target.read_text().startswith("### agentgauge: REGRESSION")
    as_json = runner.invoke(app, ["compare", "aaaa", "bbbb", "--db", str(db), "--format", "json"])
    assert json.loads(as_json.output)["verdict"] == "regression"


def test_configuration_problems_exit_2(tmp_path: Path) -> None:
    db = store_runs(
        tmp_path,
        make_run("aaaa1111", GOOD),
        make_run("bbbb2222", GOOD, minutes=5),
    )
    cases = [
        (["compare", "nope", "aaaa"], "no run matches"),
        (["compare", "aaaa", "bbbb", "--alpha", "2"], "alpha"),
        (["compare", "aaaa", "bbbb", "--output", "x.md"], "--output needs"),
        (["compare", "latest", "latest", "--suite", "missing"], "only 0 stored run"),
    ]
    for args, message in cases:
        result = runner.invoke(app, [*args, "--db", str(db)])
        assert result.exit_code == 2, (args, result.output)
        assert message in result.output


def test_ambiguous_prefix_and_disjoint_runs_exit_2(tmp_path: Path) -> None:
    other = RunResult(
        run_id="eeee5555",
        suite_name="demo",
        model="m",
        started_at=T0,
        results=(CaseResult(case_id="different"),),
    )
    db = store_runs(
        tmp_path, make_run("aaaa1111", GOOD), make_run("aaaa2222", GOOD, minutes=1), other
    )
    ambiguous = runner.invoke(app, ["compare", "aaaa", "eeee", "--db", str(db)])
    assert ambiguous.exit_code == 2 and "ambiguous" in ambiguous.output
    disjoint = runner.invoke(app, ["compare", "aaaa1", "eeee", "--db", str(db)])
    assert disjoint.exit_code == 2 and "share no case ids" in disjoint.output


def test_an_unusable_database_exits_2(tmp_path: Path) -> None:
    broken = tmp_path / "dir-not-file"
    broken.mkdir()
    result = runner.invoke(app, ["compare", "a", "b", "--db", str(broken)])
    assert result.exit_code == 2


def test_the_arguments_are_named_in_capitals_like_the_other_commands() -> None:
    group: Any = typer.main.get_command(app)
    params = group.commands["compare"].params
    metavars = {p.name: p.metavar for p in params if p.metavar and p.param_type_name == "argument"}
    assert metavars == {"baseline": "BASELINE", "candidate": "CANDIDATE"}


def noisy_db(tmp_path: Path) -> Path:
    """The baseline passes everything; a repeat of it fails c0..c9; so does the candidate."""
    return store_runs(
        tmp_path,
        make_run("aaaa1111", GOOD),
        make_run("rrrr4444", BAD, minutes=2),
        make_run("bbbb2222", BAD, minutes=5),
    )


def test_noise_turns_a_flaky_regression_into_no_significant_change(tmp_path: Path) -> None:
    db = noisy_db(tmp_path)
    assert runner.invoke(app, ["compare", "aaaa", "bbbb", "--db", str(db)]).exit_code == 1
    result = runner.invoke(app, ["compare", "aaaa", "bbbb", "--noise", "rrrr", "--db", str(db)])
    assert result.exit_code == 0, result.output
    assert "No significant change" in result.output
    assert "Run-to-run noise" in result.output and "Unstable, set aside (10)" in result.output


def test_noise_is_in_the_markdown_and_json_reports(tmp_path: Path) -> None:
    db = noisy_db(tmp_path)
    args = ["compare", "aaaa", "bbbb", "--noise", "rrrr", "--db", str(db), "--format"]
    md = runner.invoke(app, [*args, "markdown"])
    assert "Run-to-run noise: the repeat run of the baseline differed" in md.output
    assert "**Unstable, set aside (10):**" in md.output
    body = json.loads(runner.invoke(app, [*args, "json"]).output)
    assert body["tested_cases"] == 20 and len(body["unstable"]) == 10
    assert body["noise_run_ids"] == ["rrrr4444"] and body["noise_flips"] == [10]


def test_without_noise_the_output_has_no_noise_text(tmp_path: Path) -> None:
    db = noisy_db(tmp_path)
    result = runner.invoke(
        app, ["compare", "aaaa", "bbbb", "--db", str(db), "--format", "markdown"]
    )
    assert "noise" not in result.output and "Unstable" not in result.output


def test_noise_can_be_repeated_and_uses_the_suite_filter(tmp_path: Path) -> None:
    db = store_runs(
        tmp_path,
        make_run("aaaa1111", GOOD),
        make_run("rrrr4444", [True] * 5 + [False] * 5 + [True] * 20, minutes=2),
        make_run("ssss5555", [False] * 5 + [True] * 25, minutes=3),
        make_run("bbbb2222", BAD, minutes=5),
    )
    args = ["compare", "aaaa", "bbbb", "--noise", "rrrr", "--noise", "ssss", "--db", str(db)]
    result = runner.invoke(app, [*args, "--format", "json"])
    assert json.loads(result.output)["noise_flips"] == [5, 5]
    assert json.loads(result.output)["unstable"] == [f"c{i}" for i in range(10)]
    said = runner.invoke(app, [*args, "--format", "markdown"]).output
    assert "2 repeat runs of the baseline differed from it on 5, 5 case(s) respectively" in said
    assert "10 distinct case(s) were unstable" in said


def test_a_bad_noise_run_exits_2(tmp_path: Path) -> None:
    db = store_runs(
        tmp_path,
        make_run("aaaa1111", GOOD),
        make_run("bbbb2222", BAD, minutes=5),
        RunResult(
            run_id="zzzz9999",
            suite_name="demo",
            model="m",
            started_at=T0,
            results=(CaseResult(case_id="unrelated", scores=()),),
        ),
    )
    unknown = runner.invoke(app, ["compare", "aaaa", "bbbb", "--noise", "nope", "--db", str(db)])
    assert unknown.exit_code == 2 and "no run matches" in unknown.output
    stranger = runner.invoke(app, ["compare", "aaaa", "bbbb", "--noise", "zzzz", "--db", str(db)])
    assert stranger.exit_code == 2 and "share no case ids" in stranger.output
