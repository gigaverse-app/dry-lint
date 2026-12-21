"""Verify CI workflow contracts: self-check output validation, release-scope wiring, lane routing, and gate waiver."""

import json
import os
import re
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

from dry_lint import __version__

ROOT = Path(__file__).resolve().parents[1]
CI = ROOT / ".github/workflows/ci.yml"
CI_ESTA_PINNED_SHA = "86e758f844aca4e59820647fc6dda106f7b3dd53"
RELEASE_SCOPE_ACTION = f"gigaverse-app/ci-esta/actions/release-scope@{CI_ESTA_PINNED_SHA}"
VALIDATION_GATE_ACTION = f"gigaverse-app/ci-esta/actions/validation-gate@{CI_ESTA_PINNED_SHA}"
RELEASE_BRANCH = "release-please--branches--main--components--dry-lint"
RELEASE_PROFILE = "python-module"
WAIVED_JOBS = ["test", "counter", "viewer", "contracts", "dogfood"]
MANDATORY_RELEASE_JOBS = ("select-tests", "lint-ci", "package-integrity", "consumer-install")
EXPECTED_LANE_JOBS = {
    "test": ["tests"],
    "counter": ["counter"],
    "viewer": ["viewer"],
    "contracts": ["contracts"],
    "dogfood": ["dogfood"],
    "package-integrity": ["package"],
    "consumer-install": ["package"],
}
ALLOWED_ACTION_REFS = {
    "actions/checkout@v7",
    "actions/cache@v5",
    "actions/setup-node@v7",
    "astral-sh/setup-uv@v7",
    "astral-sh/setup-uv@v10.0.1",
    "gigaverse-app/ci-esta/actions/plan-work@v1",
    "gigaverse-app/ci-esta/actions/setup-cached-uv@v1",
    "gigaverse-app/ci-esta/actions/lint-ci-code@v1",
    "gigaverse-app/pytest-quint-connect/report@v1",
    RELEASE_SCOPE_ACTION,
    VALIDATION_GATE_ACTION,
    "./",
}


@pytest.fixture
def ci_workflow() -> dict:
    return yaml.safe_load(CI.read_text(encoding="utf-8"))


@pytest.fixture
def output_check(ci_workflow: dict) -> dict:
    steps = ci_workflow["jobs"]["dogfood"]["steps"]
    return next(step for step in steps if step.get("name") == "The action reports its mode and result")


def _compact(value: object) -> str:
    return " ".join(str(value).split())


def test_self_check_expects_detection_only_for_fork_pull_requests(output_check: dict) -> None:
    assert _compact(output_check["env"]["EXPECTED_MODE"]) == (
        "${{ github.event_name == 'pull_request' && github.event.pull_request.head.repo.full_name "
        "!= github.event.pull_request.base.repo.full_name && 'detect' || 'single' }}"
    )
    assert output_check["env"]["MODE"] == "${{ steps.dry-lint.outputs.mode }}"
    assert output_check["env"]["CODE"] == "${{ steps.dry-lint.outputs.exit-code }}"


@pytest.mark.parametrize("expected_mode", ["detect", "single"])
@pytest.mark.parametrize("mode", ["detect", "single", "judge", ""])
@pytest.mark.parametrize("code", ["0", "1", "2", ""])
def test_self_check_validates_mode_and_result(output_check: dict, expected_mode: str, mode: str, code: str) -> None:
    result = subprocess.run(
        [shutil.which("bash") or "bash", "-e"],
        input=(
            f"EXPECTED_MODE={shlex.quote(expected_mode)}\nMODE={shlex.quote(mode)}\nCODE={shlex.quote(code)}\n"
            + output_check["run"]
        ).encode(),  # Keep LF line endings when invoking Bash from Windows.
        capture_output=True,
    )
    # A finding (1) is a valid action result; execution errors and missing outputs are not.
    assert (result.returncode == 0) == (mode == expected_mode and code in {"0", "1"}), result.stdout + result.stderr


def test_release_scope_uses_pinned_python_module_profile_real_branch_and_overrides(ci_workflow: dict) -> None:
    """INVARIANT (I1): select-tests classifies Release Please PRs fail-closed with python-module and real branch."""
    planner = ci_workflow["jobs"]["select-tests"]
    assert planner["permissions"] == {"contents": "read", "pull-requests": "read"}
    assert planner["outputs"]["release-only"] == "${{ steps.release.outputs.release-only }}"
    assert planner["outputs"]["release-version"] == "${{ steps.release.outputs.version }}"

    steps = planner["steps"]
    checkout_idx = next(i for i, step in enumerate(steps) if step.get("uses") == "actions/checkout@v7")
    release_idx = next(i for i, step in enumerate(steps) if step.get("id") == "release")
    plan_idx = next(i for i, step in enumerate(steps) if step.get("id") == "plan")
    assert checkout_idx < release_idx < plan_idx

    checkout_with = steps[checkout_idx].get("with", {})
    assert checkout_with.get("fetch-depth") == 0
    assert "ref" not in checkout_with

    release_step = steps[release_idx]
    assert release_step["uses"] == RELEASE_SCOPE_ACTION
    assert release_step["with"]["profile"] == RELEASE_PROFILE
    assert release_step["with"]["branch"] == RELEASE_BRANCH
    overrides = [line.strip().lower() for line in release_step["with"]["override-labels"].splitlines() if line.strip()]
    assert "test:full" in overrides

    assert _compact(steps[plan_idx]["if"]) == "${{ steps.release.outputs.release-only != 'true' }}"


@pytest.mark.parametrize(
    ("release_only", "event", "planned_dogfood", "expected"),
    [
        ("true", "pull_request", True, {}),
        ("false", "pull_request", True, {"tests": True, "dogfood": True}),
        ("false", "pull_request", False, {"tests": False, "dogfood": False}),
        ("", "pull_request", True, {"tests": True, "dogfood": True}),
        ("false", "push", False, {"tests": False, "dogfood": True}),
        ("false", "workflow_dispatch", True, {"tests": True, "dogfood": False}),
        ("false", "schedule", True, {"tests": True, "dogfood": False}),
    ],
    ids=[
        "release-only-emits-empty-lanes-for-native-waiver",
        "pr-keeps-planned-dogfood-true",
        "pr-keeps-planned-dogfood-false",
        "empty-release-only-fails-closed",
        "push-forces-dogfood-true",
        "manual-dispatch-disables-dogfood",
        "scheduled-checkpoint-disables-dogfood",
    ],
)
def test_select_tests_lanes_step_handles_release_only_and_every_event(
    ci_workflow: dict,
    release_only: str,
    event: str,
    planned_dogfood: bool,
    expected: dict[str, bool],
) -> None:
    """INVARIANT (I2): lanes step emits {} only for exact release-only=='true' and enforces event dogfood rules."""
    steps = ci_workflow["jobs"]["select-tests"]["steps"]
    lanes_step = next(step for step in steps if step.get("id") == "lanes")
    planned = "" if release_only == "true" else json.dumps({"tests": planned_dogfood, "dogfood": planned_dogfood})
    # Pass inputs in stdin and capture via mktemp so the test works identically under Linux bash, Git Bash, and WSL bash.
    script = (
        "GITHUB_OUTPUT=$(mktemp)\n"
        "trap 'rm -f \"$GITHUB_OUTPUT\"' EXIT\n"
        f"RELEASE_ONLY={shlex.quote(release_only)}\n"
        f"PLANNED={shlex.quote(planned)}\n"
        f"EVENT={shlex.quote(event)}\n"
        "(\n" + lanes_step["run"] + "\n)\n"
        'cat "$GITHUB_OUTPUT"\n'
    )
    result = subprocess.run(
        [shutil.which("bash") or "bash", "-e"],
        input=script.encode("utf-8"),
        capture_output=True,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    lines = result.stdout.decode("utf-8").strip().splitlines()
    assert len(lines) == 1 and lines[0].startswith("lanes=")
    assert json.loads(lines[0].removeprefix("lanes=")) == expected


def test_release_only_waives_ordinary_suites_and_retains_packaging_and_lint(ci_workflow: dict) -> None:
    """INVARIANT (I2, I3): Ordinary suites skip on verified release-only; packaging, version, and lint stay mandatory."""
    jobs = ci_workflow["jobs"]
    for job_id in WAIVED_JOBS:
        lane = EXPECTED_LANE_JOBS[job_id][0]
        assert _compact(jobs[job_id]["if"]) == (
            "${{ !cancelled() && (needs.select-tests.result != 'success' || "
            "(needs.select-tests.outputs.release-only != 'true' && "
            f"fromJSON(needs.select-tests.outputs.lanes || '{{}}').{lane})) }}}}"
        )

    for job_id in ("package-integrity", "consumer-install"):
        assert _compact(jobs[job_id]["if"]) == (
            "${{ !cancelled() && (needs.select-tests.result != 'success' || "
            "needs.select-tests.outputs.release-only == 'true' || "
            "fromJSON(needs.select-tests.outputs.lanes || '{}').package) }}"
        )

    assert "if" not in jobs["lint-ci"]

    pkg_runs = "\n".join(step.get("run", "") for step in jobs["package-integrity"]["steps"])
    assert "pytest -q tests/test_release.py" in pkg_runs
    assert "shopt -s nullglob" in pkg_runs
    assert "uv build" in pkg_runs
    assert "twine check --strict dist/*" in pkg_runs
    assert "dry-lint --version" in pkg_runs
    assert "dist/*.whl" in pkg_runs
    assert "dist/*.tar.gz" in pkg_runs
    assert "find_spec('dryer') is None" in pkg_runs


@pytest.mark.parametrize(
    ("release_only", "release_version", "expected_ok"),
    [
        ("true", __version__, True),
        ("true", "", False),
        ("true", "999.0.0", False),
        ("false", "", True),
        ("false", "999.0.0", False),
    ],
    ids=[
        "release-only-matching-version",
        "release-only-empty-version-fails-closed",
        "release-only-mismatched-version-fails-closed",
        "normal-run-empty-release-version",
        "normal-run-mismatched-version-fails-closed",
    ],
)
def test_package_integrity_version_script_enforces_module_version_contract(
    ci_workflow: dict,
    release_only: str,
    release_version: str,
    expected_ok: bool,
) -> None:
    """INVARIANT (I3): Execute the workflow's inline version script and verify module-version fail-closed checks."""
    steps = ci_workflow["jobs"]["package-integrity"]["steps"]
    verify_step = next(step for step in steps if step.get("name") == "Verify version metadata and module version agree")
    match = re.search(r"uv run --no-sync python -c '\n(.*?)\n'\s*$", verify_step["run"], re.DOTALL)
    assert match is not None, verify_step["run"]
    env = {**os.environ, "RELEASE_ONLY": release_only, "RELEASE_VERSION": release_version}
    result = subprocess.run(
        [sys.executable, "-c", match.group(1)],
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    assert (result.returncode == 0) is expected_ok, result.stdout + result.stderr


def test_validation_gate_uses_native_release_waiver_at_pinned_sha(ci_workflow: dict) -> None:
    """INVARIANT (I4): Validation gate covers every job and natively waives only explicit ordinary suites."""
    jobs = ci_workflow["jobs"]
    gate = jobs["gate"]
    assert gate["name"] == "Validation gate"
    assert _compact(gate["if"]) == "${{ !cancelled() }}"
    assert set(gate["needs"]) == set(jobs) - {"gate"}

    gate_step = next(step for step in gate["steps"] if "/validation-gate" in step.get("uses", ""))
    assert gate_step["uses"] == VALIDATION_GATE_ACTION
    inputs = gate_step["with"]
    assert inputs["needs"] == "${{ toJSON(needs) }}"
    assert inputs["lanes"] == "${{ needs.select-tests.outputs.lanes || '{}' }}"
    assert json.loads(inputs["lane-jobs"]) == EXPECTED_LANE_JOBS
    assert inputs["release-job"] == "select-tests"
    assert inputs["release-only"] == "${{ needs.select-tests.outputs.release-only }}"
    waived = json.loads(inputs["release-waive"])
    assert waived == WAIVED_JOBS
    assert set(waived).isdisjoint(MANDATORY_RELEASE_JOBS)


def test_ci_retains_periodic_full_schedule_and_safe_concurrency(ci_workflow: dict) -> None:
    """INVARIANT (I5): Weekly scheduled full checks stay enabled and never cancel non-PR runs."""
    triggers = ci_workflow.get("on", ci_workflow.get(True))
    assert isinstance(triggers, dict)
    assert triggers["push"] == {"branches": ["main"]}
    assert "pull_request" in triggers and triggers["pull_request"] is None
    assert "workflow_dispatch" in triggers
    assert isinstance(triggers["schedule"], list) and len(triggers["schedule"]) >= 1
    assert all(isinstance(entry.get("cron"), str) and entry["cron"].strip() for entry in triggers["schedule"])
    assert ci_workflow["concurrency"]["cancel-in-progress"] == "${{ github.event_name == 'pull_request' }}"


def test_ci_workflow_preserves_third_party_action_refs_and_pins_ci_esta_release_actions(ci_workflow: dict) -> None:
    """INVARIANT (I6): No new third-party major refs; only release-scope and validation-gate use the pinned SHA."""
    used_refs = {
        step["uses"]
        for job in ci_workflow["jobs"].values()
        for step in job.get("steps", [])
        if isinstance(step, dict) and "uses" in step
    }
    assert used_refs == ALLOWED_ACTION_REFS
