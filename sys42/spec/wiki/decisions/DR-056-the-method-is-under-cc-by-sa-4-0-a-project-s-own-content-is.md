---
id: DR-056
type: decision-record
title: The method is under CC BY-SA 4.0, a project's own content is free of conditions
status: draft
created: 2026-12-22
updated: 2026-12-22
sources: ["[[SRC-059-license-what-applies-to-a-project-that-installs-the-starter]]"]
related: ["[[DT-002-starter-kit]]", "[[ISS-001-open-source-license-not-chosen]]", "[[DR-007-req42-as-umbrella-anchor]]", "[[DR-050-build-one-manifest-backed-starter-kit-per-release]]"]
tags: [decision-record]
aliases: []
kind: business
decided: 2026-12-22
decision-makers: [Gernot Starke, Peter Gerstbach]
consulted: []
informed: []
drivers: ["[[CON-002-open-source]]", "[[GOAL-005-fast-adoption]]"]
amends: []
superseded-by: []
---

# The method is under CC BY-SA 4.0, a project's own content is free of conditions

> follows [[MADR]]

## Context and Problem Statement

The [[DT-002-starter-kit|Starter Kit]] copies method files into a project's repository: the schema, the skills, the templates, the anchors and the metamodel. The project writes its specification from those templates. Which licence applies to the method, and what does it ask of the project?

## Decision Drivers

- A company must see at once that its specification stays its own and never has to be published. Doubt about ShareAlike can keep it from adopting Systems42 ([[GOAL-005-fast-adoption|GOAL-005]]).
- The metamodel builds on req42 and arc42, which are CC BY-SA 4.0. Whoever develops it further shares the result under the same terms.
- The licence has to be simple enough to state in three sentences.

## Considered Options

1. CC BY-SA 4.0 for the method, with a project's own content expressly free of conditions.
2. CC BY 4.0 for the method, with CC BY-SA 4.0 only for the files adapted from req42 and arc42.
3. MIT or CC0 for what ships, such as the templates and the schema, and CC BY-SA 4.0 for the rest.

## Decision Outcome

Chosen option: **1**, because it keeps further development of the metamodel open and answers the companies' concern in the licence text itself.

| What | Licence |
|---|---|
| Code: scripts, launcher, `maintainer/`, the dashboard | MIT |
| The method: everything else that ships in `sys42/method/`, the `sys42-` skills and the Systems42 block in `AGENTS.md` | CC BY-SA 4.0 |
| Systems42's own specification wikis | CC BY-SA 4.0 |
| A project's `sys42/spec/` and `sys42/custom/` | the project's own, no conditions |

Three sentences explain it to users:

1. Your content is yours, also when it is written from our templates. We do not treat it as an adaptation.
2. Change the method inside your organisation as you like. Nothing has to be published.
3. If you pass a changed method on to others, name Systems42 and use the same licence.

In `sys42/custom/` the origin decides. Conventions, stereotypes and templates that a project writes itself are its own. A copy of a method file stays under CC BY-SA 4.0 wherever it sits, and so do the READMEs that Systems42 ships there. An extension given back to Systems42 falls under the method's licence.

### Consequences

- Good: two licences and one rule, the same in both repositories.
- Good: nobody can develop the metamodel further and publish it under closed terms.
- Bad: ShareAlike needs explaining, and a company's legal department may still hesitate.
- Bad: whoever sells templates changed from ours has to share them under CC BY-SA 4.0.
- Bad: Systems42 v0.8.0 was released under CC BY 4.0, and that grant cannot be withdrawn for its files.

### Confirmation

`LICENSE` in both repositories, `ABOUT-SYSTEMS42.md`, the README and Getting Started state the same rule. The Starter Kit carries `sys42/method/LICENSE` with this rule and the MIT text, and its manifest lists the file.

## Pros and Cons of the Options

**Option 1.** Matches req42 and arc42, so no file needs an exception. Against it: ShareAlike is harder to understand.

**Option 2.** Easiest for companies to accept. Against it: anyone may publish a changed metamodel under closed terms, three licences apply, and the files adapted from req42 and arc42 have to be listed one by one.

**Option 3.** No conditions on what a project receives. Against it: it gives up ShareAlike for the very files that carry the method.

## More Information

[[ISS-001-open-source-license-not-chosen|ISS-001]] records the first choice of MIT and CC BY-SA 4.0. The change to CC BY 4.0 was [systems42#235](https://github.com/systems42-org/systems42/pull/235).
