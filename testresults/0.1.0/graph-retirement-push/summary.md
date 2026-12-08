# Graph First retirement delivery verification

The [default tooling contract](../../../docs/specs/default-tooling.md) covers the
Graph First retirement and setup cleanup. The
[change record](../../../docs/changes/default-tooling.md) records architecture
review of the retirement and the final review corrections.

The final Windows host run used Python 3.11.15 and Ruff 0.11.13. It recorded
**97 passed, 1 skipped**, with no failures or errors.
The skipped privacy test needs Windows symlink privileges. The test command ran
for 29.95 seconds. Lint, formatting, UI-reference integrity, requirement
mappings, coverage, documentation and privacy checks passed. The
[archive descriptor](archive.json) binds the raw results and source inventory.

Attempt 1 passed the tests but Ruff could not find its executable. Attempt 2
passed the host gates in a dedicated environment. Review found that choosing a
legacy graph cache as the evidence root escaped the privacy guard and that the
UI reference Git inventory lost its deadline. Attempt 3 exercised both fixes.
All raw attempts and verified ZIPs remain local.

The updated privacy sequence was rendered and inspected against the guard and
release paths. Its source and image are retained in the local diagram archive.
This run did not exercise live migration, product UI, devices, or performance.
Hosted CI is outside this local result.
