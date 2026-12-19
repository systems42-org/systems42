# How Systems42 is delivered: spec changes travel with the code

Note from 10 December 2026, written by Claude from a discussion with pgerstbach on 7 to 10 December. Split on 10 December from [delivery-install-into-repository.md](ingested/delivery-install-into-repository.md), which holds the context and the decision drivers. Once Systems42 installs into code repositories, its spec lives where `main` is often protected.

## Proposal

Committing drafts to `main` does not work in repositories with branch protection. Spec changes go in the same branch and PR as the code they belong to. A capture without code uses a short-lived branch, or commits directly where `main` is not protected. `status` stays the maturity signal, and promotion to `accepted` stays a human decision.

This changes the commit policy in [AGENTS.md](../AGENTS.md) and the working agreements in [CON-003](../wiki/constraints/CON-003-systems42-is-built-with-systems42.md), for `meta` too.

### Branching strategy as a project choice

Added on 11 December from the closing round of the capture of `delivery-install-into-repository.md`. Instead of one fixed commit policy, a project chooses its branching strategy in its config, for example:

- **Directly on `main`**, as `meta` does today: drafts and Issues go to `main`, promotions by pull request.
- **One branch per change**: spec changes go in the same branch and pull request as the code, for repositories with a protected `main`.

The loops read the setting and commit accordingly. The commit policy in [AGENTS.md](../AGENTS.md) becomes the default instead of the rule.

**Open: without Git.** Could a project work without Git, for example people new to code ([STK-010](../wiki/stakeholders/STK-010-people-new-to-code.md))? [FR-029](../wiki/functional-requirements/FR-029-implement-requirements.md) excludes non-Git operation, and delivery tracking and drift detection rest on Git commits. Without Git, only Capture, Inspect, Resolve and Report would work, without history or drift. A reduced mode rather than a third strategy, and not for 1.0.

## What this needs

- A decision record for the commit policy.
- Requirements for choosing a branching strategy.
