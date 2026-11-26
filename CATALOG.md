# Skill Catalog (12 Skills Across 3 Packs)

## Pack 1: `core-engineering-workflow`

| Skill | Stage | Validator Script | Artifact Output |
| :--- | :--- | :--- | :--- |
| `scope-and-frame` | `01-frame` | `skills/scope-and-frame/scripts/validate_frame.py` | `artifacts/01_frame.json` |
| `blueprint-architecture` | `03-plan` | `skills/blueprint-architecture/scripts/check_plan_tasks.py` | `artifacts/03_plan.json` |
| `tdd-red-green-refactor` | `05-tdd` | `skills/tdd-red-green-refactor/scripts/verify_tdd_sequence.py` | `artifacts/05_tdd_log.json` |
| `root-cause-debugger` | `06-debug` | `skills/root-cause-debugger/scripts/isolate_repro_check.py` | `artifacts/06_debug_trace.json` |
| `artifact-contract-checker` | `meta-chain` | `skills/artifact-contract-checker/scripts/verify_artifact_chain.py` | `artifacts/12_chain_check.json` |

## Pack 2: `execution-and-isolation`

| Skill | Stage | Validator Script | Artifact Output |
| :--- | :--- | :--- | :--- |
| `git-worktree-isolator` | `02-worktree` | `skills/git-worktree-isolator/scripts/worktree_check.py` | `artifacts/02_worktree.json` |
| `parallel-task-dispatcher` | `04-dispatch` | `skills/parallel-task-dispatcher/scripts/check_file_locks.py` | `artifacts/04_dispatch.json` |
| `branch-and-pr-finisher` | `10-finish` | `skills/branch-and-pr-finisher/scripts/check_git_cleanliness.py` | `artifacts/10_branch_summary.md` |

## Pack 3: `quality-and-release`

| Skill | Stage | Validator Script | Artifact Output |
| :--- | :--- | :--- | :--- |
| `regression-test-harness` | `07-regression` | `skills/regression-test-harness/scripts/verify_test_suite.py` | `artifacts/07_regression.json` |
| `diff-and-security-auditor` | `08-audit` | `skills/diff-and-security-auditor/scripts/audit_diff_guard.py` | `artifacts/08_audit.json` |
| `evidence-verified-release` | `09-release` | `skills/evidence-verified-release/scripts/verify_release_evidence.py` | `artifacts/09_release.json` |
| `skill-schema-auditor` | `meta-spec` | `skills/skill-schema-auditor/scripts/audit_skill_frontmatter.py` | `artifacts/11_skill_audit.json` |
