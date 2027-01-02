"""Verify CI workflow contracts: self-check output validation, release-scope, failed-first, CPU telemetry, checkpointing, per-lane evidence inputs, and timeouts."""

import fnmatch
import hashlib
import json
import shlex
import shutil
import subprocess
import tomllib
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
WORKFLOWS_DIR = ROOT / ".github/workflows"
CI = WORKFLOWS_DIR / "ci.yml"
CI_LANES = ROOT / ".github/ci-lanes.json"
WEEKLY_CHECKPOINT = WORKFLOWS_DIR / "weekly-checkpoint.yml"
DRYER = WORKFLOWS_DIR / "dryer.yml"
REVIEWED = ROOT / ".github/ci-esta-reviewed.yaml"
PYPROJECT = ROOT / "pyproject.toml"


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


def test_only_selector_and_failed_first_can_read_workflow_attempts(ci_workflow: dict) -> None:
    jobs = ci_workflow["jobs"]
    assert ci_workflow["permissions"] == {"contents": "read"}
    assert jobs["select-tests"]["permissions"] == {
        "contents": "read",
        "pull-requests": "read",
        "actions": "read",
        "checks": "read",
    }
    assert jobs["test"]["permissions"] == {
        "contents": "read",
        "actions": "read",
    }
    for name, job in jobs.items():
        if name in {"select-tests", "test"}:
            continue
        permissions = job.get("permissions", ci_workflow["permissions"])
        assert isinstance(permissions, dict)
        assert permissions.get("actions", "none") == "none"
        assert permissions.get("checks", "none") == "none"


def test_failed_first_and_runner_cpu_are_wired_in_ci(ci_workflow: dict) -> None:
    jobs = ci_workflow["jobs"]
    for job_id in ("test", "contracts"):
        assert jobs[job_id]["steps"][0]["uses"] == "gigaverse-app/ci-esta/actions/measure-runner-cpu@v1"

    test_steps = jobs["test"]["steps"]
    resolver_idx, resolver = next((i, s) for i, s in enumerate(test_steps) if s.get("id") == "prev-failures")
    assert resolver["uses"] == "gigaverse-app/ci-esta/actions/resolve-previous-failures@v1"
    assert resolver["with"] == {
        "artifact-pattern": "pytest-results-*",
        "junit-pattern": "**/junit-*.xml",
        "test-files": "pytest",
        "output": "${{ runner.temp }}/previous-failures.txt",
    }

    canary_idx, canary = next(
        (i, s) for i, s in enumerate(test_steps) if s.get("name") == "Run previous failures first"
    )
    assert canary_idx == resolver_idx + 1
    assert canary["if"] == "steps.prev-failures.outputs.has-failures == 'true'"
    assert canary["env"] == {
        "DRY_LINT_TEST_MINILM_DIR": "${{ runner.temp }}/minilm",
        "FAILURES_FILE": "${{ steps.prev-failures.outputs.failures-file }}",
        "JUNIT_XML": "${{ runner.temp }}/junit-py${{ matrix.python }}.xml",
    }

    # Exercise the canary bash step with a portable Bash `uv` function stub to verify blank-line handling,
    # argument forwarding, exit-code 5 (no tests collected) fallthrough, and real failure propagation.
    for fake_exit, expected_rc in ((0, 0), (5, 0), (1, 1)):
        script = (
            "FAILURES_FILE=$(mktemp)\n"
            "CAPTURE_FILE=$(mktemp)\n"
            'trap \'rm -f "$FAILURES_FILE" "$CAPTURE_FILE"\' EXIT\n'
            'printf "tests/test_alpha.py\\n\\ntests/test_beta.py\\n" > "$FAILURES_FILE"\n'
            "JUNIT_XML=/tmp/junit-py3.13.xml\n"
            f'uv() {{ printf "%s\\n" "$@" > "$CAPTURE_FILE"; return {fake_exit}; }}\n'
            "rc=0\n"
            "(\n" + canary["run"] + "\n) || rc=$?\n"
            'cat "$CAPTURE_FILE"\n'
            'exit "$rc"\n'
        )
        result = subprocess.run(
            [shutil.which("bash") or "bash", "-e"],
            input=script.encode("utf-8"),
            capture_output=True,
        )
        assert result.returncode == expected_rc, result.stdout + result.stderr
        assert result.stdout.decode("utf-8").splitlines() == [
            "run",
            "--no-sync",
            "pytest",
            "-q",
            "--no-cov",
            "--junitxml=/tmp/junit-py3.13.xml",
            "--",
            "tests/test_alpha.py",
            "tests/test_beta.py",
        ]

    full_idx, full_pytest = next(
        (i, s) for i, s in enumerate(test_steps) if "--cov-fail-under=100" in str(s.get("run", ""))
    )
    assert full_idx == canary_idx + 1
    assert full_pytest["env"] == {
        "DRY_LINT_TEST_MINILM_DIR": "${{ runner.temp }}/minilm",
        "JUNIT_XML": "${{ runner.temp }}/junit-py${{ matrix.python }}.xml",
    }
    assert 'rm -f "$JUNIT_XML"' in full_pytest["run"]
    assert '--junitxml="$JUNIT_XML"' in full_pytest["run"]

    upload_idx, upload = next((i, s) for i, s in enumerate(test_steps) if s.get("name") == "Upload JUnit test results")
    assert full_idx < upload_idx < len(test_steps) - 1
    assert upload["if"] == "always()"
    assert upload["continue-on-error"] is True
    assert upload["uses"] == "actions/upload-artifact@v7"
    assert upload["with"] == {
        "name": "pytest-results-py${{ matrix.python }}",
        "path": "${{ runner.temp }}/junit-py${{ matrix.python }}.xml",
        "retention-days": 7,
        "if-no-files-found": "ignore",
    }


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
    lock, archives, receipt = installs["steps"][-3:]
    assert "/verify-release-lock@" in lock["uses"]
    assert (
        lock["if"]
        == archives["if"]
        == "matrix.os == 'ubuntu-latest' && needs.select-tests.outputs.release-only == 'true'"
    )
    assert archives["env"]["RELEASE_VERSION"] == "${{ needs.select-tests.outputs.release-version }}"
    assert (
        receipt["name"]
        == "${{ fromJSON(needs.select-tests.outputs.receipts || '{}')[matrix.lane] || 'Uncached validation completed' }}"
    )


def _glob_forms(pattern: str) -> tuple[str, ...]:
    forms = {pattern}
    pending = [pattern]
    while pending:
        current = pending.pop()
        candidates = [current[3:]] if current.startswith("**/") else []
        start = current.find("/**/")
        while start != -1:
            candidates.append(current[:start] + current[start + 3 :])
            start = current.find("/**/", start + 1)
        for candidate in candidates:
            if candidate not in forms:
                forms.add(candidate)
                pending.append(candidate)
    return tuple(sorted(forms))


def _pattern_matches(path: str, pattern: str) -> bool:
    if not any(ch in "*?[" for ch in pattern):
        return path == pattern or path.startswith(f"{pattern}/")
    return any(fnmatch.fnmatchcase(path, form) for form in _glob_forms(pattern))


def _lane_identity(tree: dict[str, str], patterns: tuple[str, ...]) -> str:
    sorted_patterns = tuple(sorted(set(patterns)))
    matched = [(path, tree[path]) for path in sorted(tree) if any(_pattern_matches(path, p) for p in sorted_patterns)]
    assert matched, f"patterns matched no files: {sorted_patterns}"
    lines = [*(f"pattern\0{p}" for p in sorted_patterns), *(f"entry\0{p}\0100644\0{sha}" for p, sha in matched)]
    digest = hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()
    return f"lane-inventory-v1 {digest}"


def test_reuse_after_merge_covers_reusable_lanes_and_keeps_dogfood_fresh(ci_workflow: dict) -> None:
    jobs = ci_workflow["jobs"]
    selector = jobs["select-tests"]
    assert selector["outputs"]["lanes"] == "${{ steps.evidence.outputs.admitted-lanes || steps.lanes.outputs.lanes }}"
    assert selector["outputs"]["receipts"] == "${{ steps.evidence.outputs.receipts || '{}' }}"

    marker = next(
        step
        for step in selector["steps"]
        if step.get("name")
        == "PR evidence #${{ github.event.pull_request.number }} head ${{ github.event.pull_request.head.sha }}"
    )
    assert marker["if"] == "github.event_name == 'pull_request'"
    assert marker["run"] == "true"

    evidence = next(step for step in selector["steps"] if step.get("id") == "evidence")
    assert evidence["uses"] == "gigaverse-app/ci-esta/actions/resolve-lane-evidence@v1"
    condition = _compact(evidence["if"])
    assert "steps.release.outputs.release-only != 'true'" in condition
    assert "github.event_name == 'pull_request' || github.event_name == 'push'" in condition
    assert "!contains(github.event.pull_request.labels.*.name, 'test:full')" in condition
    for lane in ("tests", "counter", "viewer", "contracts", "package"):
        assert f"fromJSON(steps.lanes.outputs.lanes || '{{}}').{lane}" in condition

    params = evidence["with"]
    assert params["planner-job"] == selector["name"]
    assert params["reuse-after-merge"] == "true"
    assert params["planned-lanes"] == "${{ steps.lanes.outputs.lanes }}"
    assert params["lanes"] == "${{ env.REUSE_LANES }}"
    assert params["lane-keys"] == "${{ env.REUSE_LANE_KEYS }}"
    assert params["lanes-config"] == ".github/ci-lanes.json"
    assert "input-paths" not in params

    lanes_map = json.loads(selector["env"]["REUSE_LANES"])
    lane_keys = json.loads(selector["env"]["REUSE_LANE_KEYS"])
    assert set(lane_keys) == {"tests", "counter", "viewer", "contracts", "package"}
    referenced_keys = [key for keys in lane_keys.values() for key in keys]
    assert len(referenced_keys) == len(set(referenced_keys))
    assert set(referenced_keys) == set(lanes_map)
    assert "dogfood" not in lane_keys
    assert "dogfood" not in lanes_map
    assert set(lanes_map.values()) == {
        "Test (Python 3.11)",
        "Test (Python 3.13)",
        "Test the global counter",
        "Test the comparison viewer",
        "Model-based contracts",
        "Install in consumer repos (ubuntu-latest)",
        "Install in consumer repos (macos-latest)",
        "Install in consumer repos (windows-latest)",
    }

    # Every reusable lane key in resolve-lane-evidence must have an explicit closed entry in .github/ci-lanes.json.
    ci_lanes = json.loads(CI_LANES.read_text(encoding="utf-8"))
    assert "rules" not in ci_lanes and "extends" not in ci_lanes
    global_inputs = ci_lanes["global_inputs"]
    assert isinstance(global_inputs, list) and global_inputs
    assert {".github/workflows/ci.yml", ".github/ci-lanes.json"} <= set(global_inputs)
    configured_lanes = ci_lanes["lanes"]
    assert set(configured_lanes) == set(lanes_map)
    for key, entry in configured_lanes.items():
        assert isinstance(entry, dict)
        assert "roots" not in entry and "unaffected_by" not in entry
        inputs = entry["inputs"]
        assert isinstance(inputs, list) and inputs, f"lane '{key}' must declare non-empty inputs"
        for pattern in (*global_inputs, *inputs):
            assert isinstance(pattern, str) and pattern == pattern.strip() and pattern
            assert not pattern.startswith(("/", "!")) and "\\" not in pattern and "\0" not in pattern
            assert all(part not in {"", ".", ".."} for part in pattern.rstrip("/").split("/"))

    # Soundness invariants: sdist includes remain covered by the test lane (which runs `uv build`),
    # and README.md remains covered by contracts (quint-connect report) and package (wheel metadata).
    sdist_includes = set(
        tomllib.loads(PYPROJECT.read_text(encoding="utf-8"))["tool"]["hatch"]["build"]["targets"]["sdist"]["include"]
    )
    for key in ("test_311", "test_313"):
        assert sdist_includes <= set(configured_lanes[key]["inputs"])
        assert {"**/*.py", "**/*.pyi", ".github/workflows/*.yml", ".github/ci-esta-reviewed.yaml"} <= set(
            configured_lanes[key]["inputs"]
        )
    assert {"contracts", "src", "README.md", "pyproject.toml", "uv.lock"} <= set(
        configured_lanes["contracts"]["inputs"]
    )
    for key in ("pkg_ubuntu", "pkg_macos", "pkg_windows"):
        assert {
            "src",
            "action.yml",
            "scripts/install-action.sh",
            "scripts/test_action_install.py",
            "README.md",
            "LICENSE",
            "pyproject.toml",
            "uv.lock",
        } <= set(configured_lanes[key]["inputs"])

    # Every reusable job's final receipt step must bind its exact per-lane receipt key.
    expected_single_receipts = {
        "counter": "counter",
        "viewer": "viewer",
        "contracts": "contracts",
    }
    for job_id, lane_key in expected_single_receipts.items():
        final_step = jobs[job_id]["steps"][-1]
        assert final_step["name"] == (
            f"${{{{ fromJSON(needs.select-tests.outputs.receipts || '{{}}').{lane_key} "
            "|| 'Uncached validation completed' }}"
        )
        assert final_step["run"] == "true"
        assert "if" not in final_step
        assert "continue-on-error" not in final_step

    for job_id, axis, expected_pairs in (
        ("test", "python", {"3.11": "test_311", "3.13": "test_313"}),
        (
            "consumer-install",
            "os",
            {"ubuntu-latest": "pkg_ubuntu", "macos-latest": "pkg_macos", "windows-latest": "pkg_windows"},
        ),
    ):
        matrix = jobs[job_id]["strategy"]["matrix"]
        assert set(matrix[axis]) == set(expected_pairs)
        included = {entry[axis]: entry["lane"] for entry in matrix["include"]}
        assert included == expected_pairs
        assert all(lane_key in lanes_map for lane_key in included.values())
        final_step = jobs[job_id]["steps"][-1]
        assert final_step["name"] == (
            "${{ fromJSON(needs.select-tests.outputs.receipts || '{}')[matrix.lane] "
            "|| 'Uncached validation completed' }}"
        )
        assert final_step["run"] == "true"
        assert "if" not in final_step
        assert "continue-on-error" not in final_step
    assert jobs["consumer-install"]["steps"][-1]["shell"] == "bash"
    assert "receipt" not in jobs["dogfood"]["steps"][-1].get("name", "")


@pytest.mark.parametrize(
    ("edited_path", "expected_changed_lanes"),
    [
        ("viewer/diff.mjs", {"viewer"}),
        ("counter/src/tally.js", {"counter"}),
        ("contracts/campaign/campaign.qnt", {"contracts"}),
        ("contracts/campaign/conftest.py", {"contracts", "test_311", "test_313"}),
        ("tests/test_cli.py", {"test_311", "test_313"}),
        ("docs/ci.md", {"test_311", "test_313"}),
        ("documentation/index.md", set()),
        ("documentation/check_site.py", {"test_311", "test_313"}),
        ("README.md", {"test_311", "test_313", "contracts", "pkg_ubuntu", "pkg_macos", "pkg_windows"}),
        ("scripts/test_action_install.py", {"test_311", "test_313", "pkg_ubuntu", "pkg_macos", "pkg_windows"}),
        (
            ".github/workflows/ci.yml",
            {"test_311", "test_313", "counter", "viewer", "contracts", "pkg_ubuntu", "pkg_macos", "pkg_windows"},
        ),
    ],
)
def test_per_lane_evidence_hashes_isolate_unrelated_lanes(edited_path: str, expected_changed_lanes: set[str]) -> None:
    ci_lanes = json.loads(CI_LANES.read_text(encoding="utf-8"))
    global_inputs = tuple(ci_lanes["global_inputs"])
    lanes = ci_lanes["lanes"]

    sample_paths = [
        ".github/workflows/ci.yml",
        ".github/workflows/docs.yml",
        ".github/ci-lanes.json",
        ".github/ci-esta-reviewed.yaml",
        ".dry-lint/config.toml",
        ".gitignore",
        ".pre-commit-hooks.yaml",
        ".release-please-manifest.json",
        "AGENTS.md",
        "CONTRIBUTING.md",
        "LICENSE",
        "README.md",
        "action.yml",
        "pyproject.toml",
        "release-please-config.json",
        "uv.lock",
        "src/dry_lint/cli.py",
        "tests/test_cli.py",
        "scripts/install-action.sh",
        "scripts/test_action_install.py",
        "examples/gold.toml",
        "docs/ci.md",
        "documentation/index.md",
        "documentation/check_site.py",
        "contracts/quint.ini",
        "contracts/campaign/campaign.qnt",
        "contracts/campaign/conftest.py",
        "counter/package.json",
        "counter/src/tally.js",
        "viewer/diff.mjs",
    ]
    for path in sample_paths:
        assert (ROOT / path).is_file(), f"sample fixture path missing from repository: {path}"

    base_tree = {path: f"{idx:040x}" for idx, path in enumerate(sample_paths, start=1)}
    mutated_tree = {**base_tree, edited_path: "f" * 40}

    before = {key: _lane_identity(base_tree, (*global_inputs, *entry["inputs"])) for key, entry in lanes.items()}
    after = {key: _lane_identity(mutated_tree, (*global_inputs, *entry["inputs"])) for key, entry in lanes.items()}

    changed = {key for key in lanes if before[key] != after[key]}
    assert changed == expected_changed_lanes


def test_every_workflow_job_sets_timeout_minutes() -> None:
    for path in sorted(WORKFLOWS_DIR.glob("*.yml")):
        workflow = yaml.safe_load(path.read_text(encoding="utf-8"))
        for name, job in workflow["jobs"].items():
            if "uses" in job and "steps" not in job:
                continue
            timeout = job.get("timeout-minutes")
            assert isinstance(timeout, int) and timeout > 0, f"{path.name}:{name} must set a positive timeout-minutes"


def test_weekly_checkpoint_dryer_reuse_and_reviewed_decisions(ci_workflow: dict) -> None:
    checkpoint = yaml.safe_load(WEEKLY_CHECKPOINT.read_text(encoding="utf-8"))
    triggers = checkpoint.get("on", checkpoint.get(True))
    assert "schedule" in triggers and "workflow_dispatch" in triggers
    assert checkpoint["permissions"] == {"contents": "read", "actions": "write"}
    dispatch_step = checkpoint["jobs"]["dispatch"]["steps"][0]
    assert dispatch_step["uses"] == "gigaverse-app/ci-esta/actions/weekly-checkpoint@v1"
    assert json.loads(dispatch_step["with"]["workflows"]) == ["ci.yml"]

    lint_step = next(
        s for s in ci_workflow["jobs"]["lint-ci"]["steps"] if s.get("uses", "").startswith("gigaverse-app/ci-esta/")
    )
    assert ".github/workflows/weekly-checkpoint.yml" in lint_step["with"]["workflow-files"].splitlines()

    dryer = yaml.safe_load(DRYER.read_text(encoding="utf-8"))
    dryer_triggers = dryer.get("on", dryer.get(True))
    assert dryer_triggers["pull_request"]["paths"] == dryer_triggers["push"]["paths"]
    dryer_evidence = next(s for s in dryer["jobs"]["select"]["steps"] if s.get("id") == "evidence")
    assert dryer_evidence["uses"] == "gigaverse-app/ci-esta/actions/resolve-lane-evidence@v1"
    assert dryer_evidence["with"]["reuse-after-merge"] == "true"
    assert (
        dryer["jobs"]["dryer"]["steps"][-1]["name"]
        == "${{ needs.select.outputs.receipt || 'Uncached validation completed' }}"
    )

    reviewed = yaml.safe_load(REVIEWED.read_text(encoding="utf-8"))["reviewed"]
    python_selection = next(item for item in reviewed if item["suggestion"] == "python-selection")
    assert python_selection["evidence"] == ".github/workflows/dryer.yml"
    assert "--cov-fail-under=100" in python_selection["reason"]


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
