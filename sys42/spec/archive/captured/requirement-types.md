# Additional requirement types for systems42 capture

## Why

Functional requirements are  currently documented using epics and user stories. Stories work well as units of planning, but they are a poor fit for several kinds of requirements we meet regularly:

- **Multi-step interactions with failure paths.** A story describes a goal, not the flow or what happens when a step fails. These flows end up scattered across acceptance criteria or are missing entirely.
- **Single rules and properties.** Many requirements are one statement ("amounts are stored with two decimal places"). Wrapping them in "As a ... I want ..." adds noise and hides the rule.
- **Information needs.** Reports, dashboards and data exports are about content and definitions, not behaviour. No behaviour-oriented template captures what a figure actually means.

For systems42 this matters more than usual: AI agents read these requirements and act on them. An agent doesn't ask when something is ambiguous or missing; it guesses. Each type below is chosen to make a particular kind of gap visible.

## New requirement notations

### Use case (Alistair Cockburn style)

For multi-step interactions between an actor and the system. The extensions section forces the author to ask "what can go wrong at each step?", which is where most hidden requirements are found. The minimal guarantee states what must hold even when the use case fails.

### EARS requirement

For single, testable requirements. EARS (Easy Approach to Requirements Syntax, Alistair Mavin et al.) offers five sentence patterns that make trigger, state and response explicit. It is lightweight, widely used and fits ISO/IEC/IEEE 29148. Obligation (*shall / should / may*) goes in the sentence; priority (MoSCoW) goes in a separate field, so the two are not mixed up.

### Requirement in prose with acceptance criteria

For requirements that don't fit a single EARS sentence: rules with exceptions, or statements that need context. Acceptance criteria are written either as a checklist or as Given–When–Then scenarios with concrete example data. This is the fallback type; where a requirement fits EARS, EARS is preferred.

### Reporting and data requirements (new requirement)

The capture skill shall support information needs as a separate type, made of two parts:

1. **Report brief:** purpose (which decision or action the report supports), audience, guiding questions, included metrics, dimensions and filters with granularity, data freshness and frequency, format, access rights, and acceptance criterion.
2. **Metric definition:** name, business definition, calculation rule (including what is excluded), unit, rounding and time reference, data sources and owner, aggregation rule (sum, average, distinct count; not every metric can be added up across dimensions), known data quality limits, and a worked example with concrete numbers.

Delivery, scheduling, permissions and performance of reports stay ordinary EARS or quality requirements.

Why: most reporting disputes come from the same figure being understood differently ("revenue" by booking date or by delivery date, with or without cancellations). An agent cannot write a correct query from "revenue per region" without the definition, source and aggregation rule. Calculation rule and worked example should therefore be mandatory, because they translate directly into tests.

## Which type when

| Situation | Type |
|---|---|
| Unit of planning for a team | User story |
| Multi-step flow with failure paths | Use case |
| Single function or rule, easy to state | EARS requirement |
| Rule with exceptions or needing context | Prose requirement with acceptance criteria |
| Report, dashboard, export, KPI | Report brief + metric definition |

All types share stable IDs, a rationale field and links to related items, so they can reference each other without duplicating content.
