"""Verify CI workflow contracts: self-check output validation, release-scope wiring, lane routing, and gate waiver."""

import json
import shlex
import shutil
import subprocess
from pathlib import Path

import pytest
import yaml

CI = Path(__file__).resolve().parents[1] / ".github/workflows/ci.yml"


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


def test_only_selector_can_read_workflow_attempts(ci_workflow: dict) -> None:
    jobs = ci_workflow["jobs"]
    assert ci_workflow["permissions"] == {"contents": "read"}
    assert jobs["select-tests"]["permissions"] == {"contents": "read", "pull-requests": "read", "actions": "read"}
    for name, job in jobs.items():
        if name != "select-tests":
            permissions = job.get("permissions", ci_workflow["permissions"])
            assert isinstance(permissions, dict) and permissions.get("actions", "none") == "none"


def test_release_scope_only_waives_ordinary_suites(ci_workflow: dict) -> None:
    jobs = ci_workflow["jobs"]
    steps = {s["id"]: s for s in jobs["select-tests"]["steps"] if "id" in s}
    assert steps["release"]["uses"] == "gigaverse-app/ci-esta/actions/release-scope@v1"
    assert steps["release"]["with"] == {
        "allow-approved-first-run": "true",
        "profile": "python-module",
        "branch": "release-please--branches--main--components--dry-lint",
    }
    assert "steps.release.outputs.release-only != 'true'" in steps["plan"]["if"]
    gate = jobs["gate"]
    policy = gate["steps"][0]["with"]
    assert policy["release-job"] == "select-tests"
    assert policy["release-only"] == "${{ needs.select-tests.outputs.release-only }}"
    assert set(gate["needs"]) - set(json.loads(policy["release-waive"])) == {
        "select-tests",
        "lint-ci",
        "consumer-install",
    }
    assert json.loads(policy["lane-jobs"])["consumer-install"] == ["package"]
    installs = jobs["consumer-install"]
    assert "ubuntu-latest" in installs["strategy"]["matrix"]["os"]
    lock, archives = installs["steps"][-2:]
    assert "/verify-release-lock@" in lock["uses"]
    assert (
        lock["if"]
        == archives["if"]
        == "matrix.os == 'ubuntu-latest' && needs.select-tests.outputs.release-only == 'true'"
    )
    assert archives["env"]["RELEASE_VERSION"] == "${{ needs.select-tests.outputs.release-version }}"


@pytest.mark.parametrize(
    ("release_only", "event", "planned_dogfood", "expected"),
    [
        ("true", "pull_request", True, {"package": True}),
        ("false", "pull_request", True, {"tests": True, "dogfood": True}),
        ("false", "pull_request", False, {"tests": False, "dogfood": False}),
        ("", "pull_request", True, {"tests": True, "dogfood": True}),
        ("false", "push", False, {"tests": False, "dogfood": True}),
        ("false", "workflow_dispatch", True, {"tests": True, "dogfood": False}),
    ],
    ids=[
        "release-only-requires-package-and-leaves-waivers-to-gate",
        "pr-keeps-planned-dogfood-true",
        "pr-keeps-planned-dogfood-false",
        "empty-release-only-fails-closed",
        "push-forces-dogfood-true",
        "manual-dispatch-disables-dogfood",
    ],
)
def test_select_tests_lanes_step_handles_release_only_and_every_event(
    ci_workflow: dict,
    release_only: str,
    event: str,
    planned_dogfood: bool,
    expected: dict[str, bool],
) -> None:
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
