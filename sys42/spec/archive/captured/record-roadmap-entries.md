# Record roadmap entries

Systems42 should let product owners plan deliverables in R5 (Roadmap) so
the team can see what will be delivered, who is responsible, and when.
The roadmap should give the team a compact overview across planning
horizons. Near-term entries can be more precise than distant ones.

A roadmap entry describes a deliverable and refers either to functional
requirements or to architecture building blocks. It can name the
responsible person or team when known and record the planned date or
period at the precision the team can commit to.

An entry can link to resources in R4 (Resources & Teams) through `uses`.
For example, a June 2027 release can name its responsible team and link
to the requirements it delivers and the team capacity and budget it
draws on. Responsibility and resource use answer different questions.
Capacity calculation is outside this capability.

Before implementation, decide how entries represent responsibility and
timing, and how release entries relate to the existing `release` field
that groups stories in the story map. The Meta pull request delivers
the content type and its links together with R4 (Resources & Teams).
How the dashboard presents a roadmap overview is a separate question.

Capture this as a story under Requirements documentation (req42).

## Sources

- [meta#104](https://github.com/systems42-org/meta/issues/104)
- [Dashboard story map](https://github.com/systems42-org/systems42-dashboard/issues/227)
- Peter Hruschka, Markus Meuten, and Dirk Fritsch, *The Practical Guide to
  Agile Requirements Engineering*, Roadmap section, excerpt supplied in
  the discussion.
