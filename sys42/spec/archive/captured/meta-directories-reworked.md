# Meta Repository — Directory Definitions

Complete directory structure of the requirements wiki with definitions and explanations:

That's all 50+ directories. The design follows a clean separation: 

2. raw/ (human-owned sources) → 
1. wiki/ (agent-maintained knowledge) → 
3. _system/ (the engine that governs how capture and maintenance work), 
4. with _templates/ enforcing structure, 
5. docs/ providing methodology background, 
6. custom/ allowing per-project overrides, 
8. and .agents/ + .claude/ wiring it all to the AI tooling.

---

## 1 wiki/

**Definition:** The structured, interlinked **specification knowledge base** — the core of systems42 repository structure (based on ideas from req42 and arc42 - called "the metamodel" in _systems below). Technically, all pages are typed content units with YAML frontmatter. They are agent-maintained: the agent writes and cross-references; the human curates by promoting status.

**Why it exists:** Implements the Karpathy LLM-wiki pattern's "structured layer" — turning raw sources into navigable, typed, interlinked specification pages (i.e. the single source of truth used as basis for implementation and reengineering) that tools and dashboards can project from.

### 1.1 goals/

**Definition:** Business goals and vision statements (req42 section 01). Pages have stereotypes `vision` or `objective` with metrics, baselines, and targets following the PAM framework.

**Why it exists:** Captures the "why" of the system — what it should achieve and for whom — so every downstream requirement can trace back to a business motivation.

### 1.2 stakeholders/

**Definition:** Simplified personas: who cares about the system, their goals, concerns, and influence/interest grid position (req42 section 02).

**Why it exists:** Makes the people dimension explicit. Requirements that serve no stakeholder are orphaned; stakeholders without requirements have unmet needs.

### 1.3 context/

**Definition:** System boundary definition (req42 section 03): what's in scope, what's out, the context diagram (projected from edges), user roles, and external interface references.

**Why it exists:** Draws the line between the system and everything around it. Without a clear boundary, scope creep and missing interfaces are invisible.

### 1.4 external-interfaces/

**Definition:** One page per external system neighbour: partner name, data flows with direction/format/trigger. Human actors live on stakeholder pages instead.

**Why it exists:** Each integration point is a contract. Tracking them separately ensures none are forgotten and each has a clear data/protocol specification.

### 1.5 diagrams/

**Definition:** Text-syntax diagrams (PlantUML or Mermaid) with a single fenced code block per file, so agents can update them programmatically. Each links the pages it visualizes via `shows:`.

**Why it exists:** Keeps diagrams version-controlled and diff-able. The one-block-per-file rule means agents can regenerate diagrams when the underlying pages change.

### 1.6 functional-requirements/

**Definition:** Functional requirements (req42 section 04): user stories, features, and use cases. Supports multiple notations (Agile, Cockburn). Hierarchy via `parent:` wikilinks; the story map is a projection over these.

**Why it exists:** The backbone of what the system must do. The notation flexibility (stories, use cases, features) lets the wiki match the team's preferred way of working.

### 1.7 quality-requirements/

**Definition:** Quality scenarios following the Q42 dimensions: source, stimulus, environment, response, and measure. Each maps to one or more quality dimensions.

**Why it exists:** "Fast" and "secure" are meaningless without measurable scenarios. This folder forces every quality claim into a testable shape.

### 1.8 constraints/

**Definition:** Technical, organizational, or legal limits on the solution space — things the team cannot change.

**Why it exists:** Constraints narrow the design space. Recording them prevents architects from proposing solutions that violate immovable boundaries.

### 1.9 domain-terms/

**Definition:** The ubiquitous language / glossary. Terms can carry stereotypes, attributes, and UML relationships. The terminology graph and entity diagram are projections of these pages.

**Why it exists:** A shared vocabulary eliminates ambiguity. When terms carry typed relationships, the domain model emerges from the glossary itself.

### 1.10 building-blocks/

**Definition:** arc42 section 5 — black-box descriptions of system components. Hierarchy via `parent:` (empty = level 1). White-box views are projected from children, never hand-drawn.

**Why it exists:** Decomposes the system into manageable parts. The black-box-first approach forces clear responsibilities before exposing internals.

### 1.11 solution-strategy/

**Definition:** arc42 section 4 — short, motivated summaries of fundamental design decisions. Links to decision records; never restates them.

**Why it exists:** Gives newcomers the "big picture" of how and why the system is built the way it is, without duplicating the detailed decision reasoning.

### 1.12 runtime-scenarios/

**Definition:** arc42 section 6 — how building blocks interact in architecturally significant scenarios. Structured `steps:` enable automatic sequence diagram projection.

**Why it exists:** Static decomposition shows parts; runtime scenarios show how the parts collaborate. The structured steps make the sequence diagram a projection, not a hand-drawn artifact.

### 1.13 deployment-nodes/

**Definition:** arc42 section 7 — infrastructure elements (environments, hosts, containers, services). The deployment diagram is projected from these.

**Why it exists:** Bridges the gap between logical components and physical infrastructure. Knowing where blocks run is essential for performance, security, and operations.

### 1.14 crosscutting-concepts/

**Definition:** arc42 section 8 — practices applied across multiple building blocks (logging, error handling, etc.). Distinct from domain terms (definitions) and decision records (choices).

**Why it exists:** Some concerns cut across every component. Recording them once avoids inconsistency and duplication across building block descriptions.

### 1.15 decisions/

**Definition:** Decision records following MADR format. Only for choices that are cross-cutting, expensive to reverse, and involve genuine alternatives. Standing rules go into requirements instead.

**Why it exists:** Captures the reasoning behind pivotal choices so future team members understand not just what was decided but why, and what alternatives were rejected.

### 1.16 issues/

**Definition:** Open questions, contradictions, gaps, and ambiguities. First-class content units that cross-cut every other type.

**Why it exists:** Uncertainty is inevitable. Making it visible prevents it from hiding in assumptions. Issues are where unresolved questions land after the human declines to answer immediately.

---

## 2 raw/

**Definition:** Immutable source material — the human-owned layer. The agent reads but never edits originals here.

**Why it exists:** Preserves the provenance chain. Every claim in the wiki traces back to a source here, so nothing is invented or ungrounded.

### 2.1 (top level — inbox)

**Definition:** The landing zone for new, not-yet-captured sources. Files are moved to `ingested/` after the capture workflow completes.

**Why it exists:** Gives the human a simple drop point. The inbox pattern makes it obvious which sources still need processing.

### 2.2 ingested/

**Definition:** Archive of sources that have already been captured into wiki pages. Originals are moved here from the top-level inbox after capture.

**Why it exists:** Separates "done" from "to do" without deleting anything. The original is preserved for audit and re-capture.

#### 2.2.1 arc42-template-EN-withhelp-markdown/

**Definition:** The arc42 architecture template (English, Markdown with help text) — reference material for the architecture sections.

**Why it exists:** Captured as a source so the wiki's architecture sections can reference the canonical template structure.

#### 2.2.2 systems42-logo/

**Definition:** The systems42 logo assets, captured as a source.

**Why it exists:** Brand assets entered through the capture workflow and are now available for reference by wiki pages and diagrams.

### 2.3 sources/

**Definition:** Slim provenance records (frontmatter + summary) for every captured source. These are the agent-authored metadata files that link raw material to wiki pages.

**Why it exists:** The bridge between raw material and wiki content. Each record says what was captured, when, and which wiki pages it fed.

### 2.4 assets/

**Definition:** Binary or non-text assets associated with sources (images, PDFs, etc.).

**Why it exists:** Not everything is text. Images, diagrams, and documents that accompany a source need a home alongside it.

### 2.5 color-discussion/

**Definition:** Source material from a color/branding discussion — domain-specific raw input.

**Why it exists:** Preserves the original discussion material that informed branding decisions captured in the wiki.

### 2.6 examples/

**Definition:** Example documents or reference material used during requirements work.

**Why it exists:** Holds illustrative material that informs but isn't directly captured — templates, sample outputs, reference formats.

---

## 3 _system/

**Definition:** The wiki's operational machinery — workflows, anchors, metamodel, and scripts. Co-evolved with the human; changes require a PR.

**Why it exists:** Separates the "how the wiki works" from "what the wiki says." This is the engine room: method definitions, automation, and structural rules.

### 3.1 anchors/

**Definition:** Reusable methodological standards: SMART goals, PAM framework, user-story format, INVEST criteria, MoSCoW prioritization, MADR decision records, req42. Method knowledge, not domain knowledge — stable references that templates and instances cite by alias.

**Why it exists:** Avoids restating method definitions in every page. A single anchor is the source of truth for how a standard is applied across the wiki.

### 3.2 metamodel/

**Definition:** The explicit metamodel: machine-readable definitions of every type, relation, framework block, and projection. The linter checks templates and dashboards against it.

**Why it exists:** Makes the wiki's structure formally verifiable. Without it, structural drift between templates, pages, and dashboards would be invisible. *Das geht hoffentlich besser*

#### 3.2.1 types/

**Definition:** One page per content type (Goal, Stakeholder, FR, etc.) with machine-readable frontmatter defining fields, constraints, and status lifecycle.

**Why it exists:** The authoritative definition of what each content type contains and how it behaves. Templates are generated from these.

#### 3.2.2 relations/

**Definition:** Definitions of the named relationships between types (refines, realizes, drives, etc.) — the edges in the knowledge graph.

**Why it exists:** Makes the link vocabulary explicit. A `realizes:` link means something specific; this folder defines what.

#### 3.2.3 frameworks/

**Definition:** Framework block definitions (req42 sections, arc42 sections) that map content types to their methodological homes.

**Why it exists:** Bridges the content types to the req42/arc42 methodology. Each framework section knows which types belong to it.

#### 3.2.4 notations/

**Definition:** Notation definitions (Agile, Cockburn, etc.) that functional requirements can adopt, with their notation-specific fields and levels.

**Why it exists:** Different teams write requirements differently. The notation system lets one FR type support multiple styles without splitting the type.

#### 3.2.5 projections/

**Definition:** Definitions of derived views (story map, context diagram, terminology graph, entity diagram, etc.) — what gets computed from the wiki pages rather than stored.

**Why it exists:** Projections are views, not data. Defining them here means dashboards know what to compute and from which pages.

#### 3.2.6 rules/

**Definition:** Validation and consistency rules that the linter enforces across the wiki.
*Who is the linter*

**Why it exists:** Automated guardrails. Rules catch broken links, missing fields, and structural violations before they accumulate.

### 3.3 scripts/

**Definition:** Automation scripts, primarily `metamodel-lint.py` which checks templates and dashboards against the metamodel.

**Why it exists:** The metamodel is only useful if it's enforced. These scripts do the enforcement.

#### 3.3.1 tests/

**Definition:** Tests for the automation scripts.

**Why it exists:** The linter itself needs to be correct. Tests verify that validation rules catch what they should and pass what they should.

### 3.4 workflows/

**Definition:** Step-by-step procedures for the agent: `capture.md`, `bootstrap.md`, inspect, resolve, etc. The detailed "how to operate" instructions that AGENTS.md references.

**Why it exists:** Repeatable, documented procedures ensure consistency across runs. Any agent (or human) can follow the same steps and get the same structural result.

---

## 4 _templates/

**Definition:** One template file per content type, defining the YAML frontmatter schema and body structure. Every new wiki page is created from its matching template.

**Why it exists:** Ensures structural consistency across all pages of the same type. The metamodel validates against these, and agents use them to create well-formed pages.

---

## 5 docs/

**Definition:** Reference documentation — methodological background, not project content.

**Why it exists:** Provides the deeper "why" behind the wiki's structure for anyone who needs to understand the req42/arc42 methodology, without cluttering the wiki itself.

### 5.1 req42/

**Definition:** Fuller reference for the req42 requirements framework whose sections the wiki's content types implement.

**Why it exists:** The anchors are concise references; this folder holds the complete methodology documentation for deeper study.

### 5.2 methods/

**Definition:** Methodology documentation — how the wiki's methods work in detail.

**Why it exists:** Explains the reasoning behind methodological choices that shape the wiki's structure and workflows.

### 5.3 patterns/

**Definition:** Documented patterns used in the wiki's design and operation.

**Why it exists:** Captures reusable solutions to recurring problems in requirements management and wiki operation.

### 5.4 sections/

**Definition:** Per-section documentation for the req42/arc42 framework sections.

**Why it exists:** Each framework section has nuances. This folder provides section-by-section guidance beyond what the anchors and templates encode.

### 5.5 superpowers/

**Definition:** Documentation for the "superpowers" — advanced capabilities the wiki + agent combination enables.

**Why it exists:** Documents what becomes possible when structured requirements meet agentic automation — capabilities beyond what either achieves alone.

#### 5.5.1 plans/

**Definition:** Planning documents for superpower features.

**Why it exists:** Tracks the design thinking behind capabilities that are being developed or considered.

#### 5.5.2 specs/

**Definition:** Specifications for superpower features.

**Why it exists:** Holds the detailed specifications for superpowers that have moved past the planning stage.

---

## 6 custom/

**Definition:** Project-specific customizations that override or extend AGENTS.md conventions. Human-owned; never overwritten by method syncs.

**Why it exists:** Every project is different. This is the escape hatch: project-specific rules, notations, and conventions that take precedence over the generic schema.

### 6.1 notations/

**Definition:** Project-specific notation definitions beyond the built-in ones (Agile, Cockburn).

**Why it exists:** When a project needs a notation the standard set doesn't cover, it goes here rather than modifying the shared metamodel.

---

## 7 brand/

**Definition:** Brand assets for the project/product (logos, colors, identity material).

**Why it exists:** Keeps visual identity material in the repo so diagrams, dashboards, and exports can reference canonical brand assets.

---

## 8 .agents/

**Definition:** Harness-agnostic agent configuration. Skills live here once; harness-specific folders symlink to them.

**Why it exists:** The wiki is designed to work with any agentic harness, not just Claude Code. This is the canonical location for skills and agent definitions.

### 8.1 skills/

**Definition:** One subfolder per skill, each containing a `SKILL.md` with instructions.

**Why it exists:** Skills are the wiki's operational verbs — capture, grill, implement, recover. Each is a self-contained procedure an agent can follow.

*Es fehlen einige unserer Loops, und die Namen sind noch falsch*

#### 8.1.1 capture/

**Definition:** The capture workflow skill — guides the agent through ingesting a raw source into wiki pages (with mandatory grilling).

**Why it exists:** Capture is the most common and most complex operation. A dedicated skill ensures the grilling gate, provenance tracking, and cross-referencing happen every time.

#### 8.1.2 grill-requirements/
*Sollte inspect heißen*

**Definition:** The grilling skill — stress-tests requirements material before it enters the wiki, asking probing questions to surface gaps and ambiguities.

**Why it exists:** Requirements that enter the wiki unchallenged carry hidden assumptions. Grilling is the quality gate that catches them.

*#### 8.1.3. Resolve fehlt noch*

#### 8.1.3 implement/

**Definition:** The implement skill — guides delivery-related work on functional requirements.

**Why it exists:** Bridges the gap between requirements and code. Tracks which FRs have been delivered and verified.

#### 8.1.4 new-project/ *sollte nr. 1 sein*

**Definition:** The new-project skill — bootstraps a fresh wiki for a new project from this meta template.

**Why it exists:** Starting from scratch is error-prone. This skill ensures a new project wiki has the right structure, templates, and conventions from day one.

#### 8.1.5 recover/

**Definition:** The recovery skill — helps recover from inconsistent wiki state or failed operations.

**Why it exists:** Things go wrong. Broken links, orphaned pages, and failed captures need a systematic way to diagnose and fix.

#### 8.1.6 requirements-wiki/

**Definition:** The main *specication-wiki skill* — the entry point for general wiki operations.

**Why it exists:** The umbrella skill that orients the agent to the wiki's structure and available operations before diving into a specific task.
*Frage: Was tut der Skill wirklich?*

---

## 9 .claude/

**Definition:** Claude Code-specific configuration: settings, permissions, and skill symlinks.

**Why it exists:** Claude Code reads skills only from `.claude/skills/`. The symlinks here point back to `.agents/skills/` so both paths work without duplication.

### 9.1 skills/

**Definition:** Symlinks to `.agents/skills/<name>/` — Claude Code's view of the same skills.

**Why it exists:** Avoids maintaining two copies. The canonical skill lives in `.agents/`; Claude Code finds it through the symlink.

---

## 10 .obsidian/

**Definition:** Obsidian vault configuration (plugins, themes, workspace layout).

**Why it exists:** The wiki is designed to be browsable and editable in Obsidian. This folder stores Obsidian-specific settings so the vault works out of the box when opened.
