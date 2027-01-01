# Contributing

Install Python 3.11+ and [uv](https://docs.astral.sh/uv/), then:

```bash
uv sync --locked
uvx pre-commit install
uv run ruff check .
uv run ruff format .
uv run python -c "from tree_sitter_language_pack import download; download(['lean'])"
uv run pytest -q --cov
uv build
```

When changing the action installer, also run `uv run python scripts/test_action_install.py` with Bash and uv
on PATH. It performs real installs in temporary Python and Node repositories; CI runs it on Linux, macOS and
Windows. The ordinary pytest suite stays offline.

- **Tests use real objects.** A temporary git repository stands in for a pull request; judges run as real
  subprocesses, or against `httpx.MockTransport`. New code needs full coverage, and a bug fix needs a test of the
  invariant it broke.
- **Thresholds and judge wording come from measurements.** If you change them, re-measure and update
  [docs/benchmark.md](docs/benchmark.md). If you change the Jev questions, bump `PROMPT_VERSION`.
- **Stateful rules are locked by model-based contracts.** `contracts/campaign/campaign.qnt` is the specification of
  the discovery campaign ledger (admission, settlement, revisions). [pytest-quint-connect](https://github.com/gigaverse-app/pytest-quint-connect)
  replays histories Quint generates from it against the real `CampaignStore`, and planted mutants prove the check can
  fail. Run it with `uv sync --group quint` then `uv run pytest -c contracts/quint.ini contracts --quint-require-complete`
  (needs Node.js 22+). After editing the model, run `uv run pytest-quint-connect codegen contracts/campaign/quint-connect.json`
  and commit the regenerated driver base. Change the model only when the ledger's intended rules change.
- **CI runs only what a change can affect.** [CI-esta](https://github.com/gigaverse-app/ci-esta)'s `plan-work`
  plans whole lanes before any runner starts: `tests`, `counter`, `viewer`, `contracts`, `package` (consumer
  installs) and `dogfood`, the names the jobs' conditions read. A change selects a lane through what its jobs run:
  the tests that import it ([pytest-selective](https://github.com/gigaverse-app/pytest-selective) for Python, Bun's
  module graph for `counter` and `viewer`), and the scripts and actions the job executes. A documentation-only
  pull request runs the workflow lint and the required `Validation gate`, and no tests. When a test or a script
  starts reading a file by path, declare it next to the reader (a `<test>.gv-dependency.yaml` sidecar, which
  `pytest-selective audit --write-declarations` writes, a scoped `.gv-dependencies.yaml` shared rule,
  or a `# gv:test-dependency: PATH` comment). `tests/.gv-dependencies.yaml` owns the repeated extractor
  imports: add a reader to the matching rule instead of copying the module list. Keep script-specific
  inputs scoped to their actual readers and preserve `content` versus `import`; a broad test glob would
  silently add dependencies to unrelated tests. `ci-esta lanes
  --base origin/main` shows what a change would run and why. [.github/test-lanes.json](.github/test-lanes.json)
  holds the one rule the graphs cannot see: `dogfood` judges every changed source file. Lockfiles and
  `pyproject.toml` normally run every lane. Use `test:full` for full validation. A `test:*` label, a stale base,
  an API error or a rerun after jobs already ran disables the release shortcut.
- **Release checks and post-merge reuse.** Only `select-tests` gets `actions: read` and `checks: read`, both to verify
  an approval before the first job ran and to reuse matching passing first-attempt PR receipts after merge via
  `resolve-lane-evidence@v1`. Reusable lanes (`tests`, `counter`, `viewer`, `contracts`, `package`) record completion
  receipts after all checks succeed; `dogfood` stays uncached on `push` so `main` still folds merged PRs into the ledger,
  and `release-only`, `workflow_dispatch`, and `test:full` runs execute fresh.
  GitHub can number an approved bot run's first execution as attempt 2. We opt in with `allow-approved-first-run` so CI-esta
  can verify that attempt 1 required approval for the GitHub Actions bot and started zero jobs.
  If CI-esta lacks this input or cannot verify the approval, attempt 2 follows normal CI.
  On the first execution CI-esta verifies that the project, lock, manifest and module versions advance
  together, with only an optional changelog edit. The gate can then waive the ordinary
  suites. Workflow lint and all three consumer installs remain required. Linux also verifies the lock offline,
  builds both distributions, checks their metadata and tests isolated installs against the verified version.
  Other changes follow normal lane selection. The optional Dryer workflow stays outside the gate.
- **Assets.** Regenerate them from `docs/assets/lint.png` with `uv run --with pillow python scripts/make_assets.py`, then
  `uv run --with playwright==1.58.0 python scripts/render_png.py`.
