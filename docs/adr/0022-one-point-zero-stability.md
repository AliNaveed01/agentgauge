# 22. What 1.0 keeps stable

Date: 2026-11-30

## Status

Proposed for the 1.0.0 release. The owner approves it by merging the pull request that adds it.

## Context

Until now every release was 0.x, where anything could change. 1.0 is a promise, and a promise is only useful if it says what it covers. The tool is used through its command line, suite files, stored runs and GitHub Action; its Python modules were built to serve those, not as a library.

## Decision

From 1.0.0, a breaking change to any of the following needs a new major version. Additions do not.

- **The command line:** command and option names, what they mean, and the exit codes in the [command reference](../cli.md).
- **The suite format:** the YAML and JSONL fields, the scorer names and their parameters (for example `check_args`), and the `agent`, `tools` and `tool_mocks` blocks.
- **Stored runs:** a database written by an older version is migrated in place and keeps working. Migrations only add.
- **The GitHub Action:** its inputs, its outputs and its exit-code behaviour.
- **The statistical rule:** a regression is p below alpha and a drop larger than `--max-drop` ([ADR 0017](0017-regression-comparison.md)). Changing that rule is breaking, even though the code behind it may change.

Not covered, and free to change in a minor release:

- **The Python modules.** The package is importable and typed, but only the command line is the supported interface. Anything you import may move or change.
- **Output text:** error messages, table layouts, the HTML report's markup and styling, and the markdown wording of a comparison. Machine-readable output (JSON from `compare`) may gain fields but will not drop or rename them.
- **The judge's built-in prompts** and so the scores they produce. Calibrate your judge again after upgrading.
- **Numbers in the docs and benchmarks,** which are measurements from one machine on one day.

A deprecated option keeps working for at least one minor release and prints a warning on stderr before it is removed in the next major.

## Consequences

- Features that would need a breaking change now wait for 2.0, so options added from here on should be chosen with more care.
- Keeping the Python modules out of the promise leaves room to restructure them. If people start importing them, publishing a small supported API becomes a minor-release job.
- This policy is written down but untested; the exit codes and the suite format are covered by tests, the rest by review.
