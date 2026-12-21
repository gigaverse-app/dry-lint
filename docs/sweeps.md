# Sweep a repository and ratchet its duplication

dry-lint is a linter. It lists suspected duplication and fails checks according to the configured judge and
threshold. A human or agent decides whether to refactor, runs the tests, and opens the pull request.
dry-lint does not edit application code, create branches, or open pull requests.

An adopting repository can accept its existing debt without accepting new copies. A baseline records specific
judged duplicate pairs and their logic hashes. Removing one allowance never creates room for another pair.

## Initialize once

Choose the repository's judging preset and credentials as described in [judges.md](judges.md). For example,
with the adopter's TypeSafe key in `TYPESAFE_AI_API_KEY`:

```toml
# .dry-lint/config.toml
preset = "jev"
[budget]
usd = 0.04
```

```bash
dry-lint sweep --init --budget-usd 1 --readme README.md --repository OWNER/NAME --branch DEFAULT
```

`--budget-usd 1` is ample for Jev (273 pairs cost $0.010); a Claude preset such as `sonnet` needs about `5`.
Without a judge key on the machine, the [bootstrap workflow](../examples/dry-lint-bootstrap.yml) runs this sweep in
GitHub Actions and uploads the files to commit ([CI route](ci.md#no-judge-key-on-your-machine)). A later `sweep`
without `--init` needs the committed baseline; without one it says so and points back to `--init`.

Review and commit `.dry-lint/baseline.json`, `.dry-lint/progress.json`, the settings and README. `--init` refuses
to overwrite an existing baseline. The larger one-off budget does not change the configured PR budget.
Every proposed pair must have a completed judgment before initialization writes anything.

The sweep queries every extracted function using the same nearest-neighbour detector as PR checks: each
function's closest look-alikes, up to `neighbours` (3), plus every remaining baseline pair. `dry-lint scan` lists
fewer: only pairs that are each other's single closest look-alike, a quick view of the backlog. So the sweep judges
more pairs than `scan` shows, and both report how many pairs a declared pattern or inline decision settled
("skipped by rule"). Its audit includes both warnings and blocking findings. Only pairs at the blocking threshold receive allowances.
This is a detector's bounded candidate set, not exhaustive proof that all semantic duplication was found.
The default scope excludes test and migration directories; inspect the include/exclude settings before adopting.
Unsupported or invalid source cannot silently disappear from a strict scan.

## Review the audit and clean up deliberately

```bash
dry-lint sweep --budget-usd 1 --report audit.json --output audit.md
# A human or agent reviews the list, refactors selected code, and runs its tests.
dry-lint sweep --update --budget-usd 1 --readme README.md --repository OWNER/NAME --branch DEFAULT
```

The first command is read-only except for explicitly requested report files and the verdict cache. The second
updates metadata after a complete audit. Commit those metadata changes with the refactor. Both commands fail
if they discover a new blocking duplicate; neither can broaden the baseline.

Known debt is revisited even when its pair falls out of the nearest-neighbour ranking. A removed function or a
new `separate` verdict clears its allowance. An ignore, distinct-from comment or declared pattern dismisses it,
which is recorded separately and never counted as cleanup. A changed function that remains a duplicate is new
debt until it is fixed or explicitly dismissed. Moving or renaming code is subject to fresh detection.

Detection scope, extractors, comparer, thresholds and judge configuration are bound to the baseline. Changing
them requires an explicitly reviewed migration; ordinary sweeps cannot manufacture progress by narrowing scope.
Budget changes and human pattern decisions do not change that detection contract.

## Resume a large scheduled sweep

When the weekly queue exceeds one budget, keep completed verdicts across runs. Use one sweep per job,
serialize scheduled runs, and grant that job only `actions: read` and `contents: read` to restore its own artifacts.
The action remains read-only by default. Set `sweep-update: 'true'` to record cleanup in the working tree
after the audit passes. The action returns `sweep-updated: true` only on that successful path.
No second paid sweep is needed.

```yaml
- uses: gigaverse-app/dry-lint@v1
  with:
    mode: sweep
    baseline: .dry-lint/baseline.json
    require-complete: 'true'
    budget-usd: '5'
    sweep-checkpoint: 'true'
    sweep-update: 'true'
    anthropic-api-key: ${{ secrets.ANTHROPIC_API_KEY }}
```

`sweep-checkpoint` replaces the ordinary cache for sweeps. A scheduled run reads the newest available
checkpoint among the previous five completed schedules of this same workflow, branch, job and repository.
A failed audit can contribute judgments but can never grant clearance. The normal store rules recheck every
pair, including changed logic and judge versions. Missing or invalid records require fresh judgments.
Artifact lookup and download failures stop before spending. Manual runs neither consume nor supply checkpoints.

Artifacts expire after 30 days and contain verdicts, including judge explanations and function names.
Only enable this in repositories where artifact readers may see that material. Each invocation retains
its original budget. Single-judge sweeps now ask about active baseline pairs first within each policy
priority and save batches of 64 answers, so an outage preserves earlier batches. Every other candidate
still needs a judgment before the baseline can advance. An incomplete run exits 2 and reports deferred pairs. Its requested JSON report
remains available for review. Keep the same `--store` directory to resume local runs. A backlog
can still grow if new work arrives faster than the budget covers.

## Make the CI check required

```yaml
- uses: gigaverse-app/dry-lint@v1
  with:
    typesafe-api-key: ${{ secrets.TYPESAFE_AI_API_KEY }}   # your secret's name
    baseline: .dry-lint/baseline.json
    require-complete: 'true'
```

On a PR, the spending cap leaves unassessed pairs visible as warnings. The check exits 0 when those
warnings are its only findings, including with `--baseline` and `--require-complete`.
New blocking duplicates exit 1. Missing judge credentials or failed escalation still fail strict checks.
Initializing or advancing the baseline requires complete evidence, including for budget-deferred pairs.

Baseline enforcement rejects `--warn-only` and ignores the override label. Deliberate distinct concepts must
be documented using the existing inline/pattern decisions, rather than widening an allowance.

For a local equivalent, use:

```bash
dry-lint check --base origin/main --baseline .dry-lint/baseline.json --baseline-ref origin/main --require-complete
```

`--baseline-ref` verifies that the proposed baseline cannot widen the target branch's allowances. The Action
does this automatically for same-repository PRs. Fork judging reads the trusted default branch's baseline.
Keep a fork's detection job named `dry-lint detect`; require the separate judged `dry-lint` check, never the
detection-only job. Install the [fork judge workflow](../examples/dry-lint-judge.yml) with the same baseline and
strict inputs. Branch rules must require `dry-lint` from GitHub Actions.

Set the Action's `python-version: '3.14'` when the repository uses Python 3.14 syntax. The default parser is
3.13, independent of the application's installed dependencies. Index publishers and consumers must use the
same parser version; an incompatible index is rebuilt under the existing contract validation rules.

[How CI runs dry-lint](ci.md) shows how the check, the fork judge and the ratchet fit together.
For the full setup, including local hooks, PR accounting and a standing ratchet PR, use the
[adoption playbook](adoption-playbook.md) and [audit workflow example](../examples/dry-lint-audit.yml), which
calls dry-lint's reusable [audit workflow](../.github/workflows/audit.yml).

## Periodic audits

Use `mode: sweep`, the same judging inputs, and an explicit audit budget in a scheduled or manually dispatched
workflow. The Action writes its audit to the job summary and `$RUNNER_TEMP/dry-lint/report.json` and `comment.md`.
Retain these as workflow artifacts. It does not commit files or open PRs. A newly discovered blocking pair
outside the accepted baseline fails the audit so a maintainer can investigate it.

## README sticky and Shields.io badge

`--readme README.md --repository OWNER/NAME` maintains a block between `dry-lint-progress` markers. It preserves
the surrounding README, lists remaining/retired/dismissed pairs separately for functions and models, and links to
both baselines and the audit workflow. Use `--branch`
when the published default branch differs from `main`.

With the repository's counter key and a configured model baseline, the sign shows three independent counts:
confirmed function duplicates kept out of pull requests, read live from the
[global counter](../README.md#the-counter), accepted function pairs remaining, and reviewed model pairs remaining.
The latter two tiles also show retired and dismissed pairs. The table below the image keeps these counts
readable without the counter service. Without a model baseline it says **Not initialized**, not zero.
The backlog counts travel in the sign's address, so they change only when the block is refreshed.
In GitHub Actions the sweep takes the key from the repository's own id
(`GITHUB_REPOSITORY_ID`); elsewhere pass `--repository-id`, or the sweep keeps the key of the sign already in the
block. `--no-counter-card` leaves the sign out, for example when the repository opts out of sharing its totals with
`share-totals: "false"`; the block then shows a progress badge and a table instead.

Refresh both inventories after model retirement, or upgrade an existing README without another judge run:

```bash
dry-lint progress --readme README.md --repository OWNER/NAME
```

This command validates and renders existing baseline files without changing them or calling a judge. It reads
the model path from `models.baseline`; `--baseline` selects a custom function baseline. A missing configured file
is an error. `model-baseline --update --readme README.md --repository OWNER/NAME` can refresh the block directly.
Scheduled audits should run `progress` after both ratchets succeed, before staging the metadata PR.

The generated `.dry-lint/progress.json` follows the [Shields.io endpoint schema](https://shields.io/badges/endpoint-badge).
Its badge URL is ready to copy from the README block. It reads the committed public JSON file, so no new service
or deployment is needed. Private repositories need their own public aggregate endpoint to expose a badge.

Counts mean accepted pairs within the configured inventories, not deleted lines or guaranteed repository-wide totals.
**Retired** means a side was removed, or, for functions only, a judge now finds the pair separate. It does not
prove a refactor. Model retirement still requires source evidence; a low atomic score cannot retire it.
They start at zero cleaned. They change only when reviewed metadata is published to the badge's branch.
Existing [PR prevention totals](github-action.md#the-ledger) retain their separate meaning. A baselined pull
request's sticky credits the accepted pairs it cleans up as **from the accepted backlog**, on the same evidence
the audit accepts; that is a preview for reviewers, and the audit stays the authority for the badge.

## State and validation

The baseline has independent schema 1 and stores names, hashes and outcomes, without source code or credentials.
It is reviewed adoption policy, separate from the disposable verdict cache. A missing cache costs rejudging;
an incomplete run cannot change the baseline. Losing the baseline is an error, not permission to start over.

The CLI and Action tests use temporary Git repositories and real judge subprocesses. They exercise unchanged
debt, cleanup, reintroduction, policy/allowance tampering, malformed source, incomplete judgments, fork failures,
read-only audits and idempotent README generation. The Anthropic judge optionally accepts `retry_malformed = true`
for one retry of malformed JSON; a second failure still fails rather than inventing a verdict. This option can
make an additional paid request and is off by default, preserving one-attempt replay accounting.
