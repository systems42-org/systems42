# Dashboard building block

2026-10-28 — note from the user's request during the PR #29 review.

Add **Dashboard** as a building block of Systems42, so the wiki and dashboard
show building-block relationships using real project content. It provides the
readable, browsable view of the specification for people without Obsidian.

Map these existing functional requirements to it through their
`building-blocks:` (`concerns`) assignment:

- [[FR-010-requirements-dashboard]]
- [[FR-011-configure-what-the-dashboard-shows]]
- [[FR-012-visualise-the-requirements-hierarchy]]
- [[FR-013-hide-cross-references-and-metadata]]

During capture, also identify which requirements belong in the block's
`drivers:` list. Keep assignment (`concerns`) distinct from the requirements
the block answers (`drivers`); neither relationship establishes delivery status.
