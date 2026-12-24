# Agent development template

Spec-driven, agent-assisted development with usability review, requirement coverage,
two fresh final reviewers, protected PRs, CI and inspectable releases. Includes a
small replaceable Python CLI; application languages/build tools are configurable.

## Start a project

Click **Use this template**, clone your new repository, then:

```sh
git switch -c chore/project-setup
python tools/bootstrap.py init --name my-project --repository OWNER/REPO
python -m pip install -r requirements-dev.txt
git config core.hooksPath .githooks
python tools/quality.py
```

Follow [onboarding](docs/ONBOARDING.md) to adapt the stack, obtain fresh reviews,
open a PR and activate branch protection. Repository settings/secrets and global
agent configuration are not copied. AI reviews run in your agent session; CI
validates their recorded candidate approvals, not reviewer identity.
Long runs print an attach command for the [local status viewer](docs/LOCAL_MONITORING.md).

[Coding practice](docs/CODING_PRACTICE.md) · [Workflow](docs/WORKFLOW.md) · [Architecture](docs/ARCHITECTURE.md) | [Code and feature atlas](docs/architecture/README.md) ·
[Design](docs/DESIGN.md) · [Coverage](docs/coverage.md) ·
[Release guide](docs/RELEASING.md) · [Changelog](CHANGELOG.md)

For an existing project, use [the adoption guide and ready-to-use prompt](docs/ADOPTING.md).

Use ordinary source tools directly; no graph setup is required.
Optional multi-repo architecture & concept knowledge base: [Architecture KB setup](docs/ARCH_KB_SETUP.md) ([`arch-kb` skill](.agents/skills/arch-kb/SKILL.md)).
Maintain [latest approved UI references](docs/ui-reference/README.md) for UI changes.

Test evidence: [privacy policy](docs/PRIVACY.md). Personal app captures stay local;
public artifacts contain only guarded host results and reviewed synthetic fixtures.

Every version release requires an architecture expert and two final reviewers;
see [release procedure](docs/RELEASING.md#release-architecture-review).
