---
title: Type, stereotype and plain term
author: Gernot Starke
date: 2026-11-30
origin: Claude Code discussion on simplifying the metamodel
---

# Type, stereotype and plain term

Source: Gernot Starke asked why the metamodel has both types and stereotypes,
and whether they can be merged. The discussion concluded that they answer
different questions and should both stay, but that the line between them
needs a definition. This note holds the resulting proposals for capture.

## Why not merge them

- Turning every stereotype into a type adds about nine folders and ID
  prefixes, many cross-type edges, and reverses DR-016 (goals) and DR-039
  (one domain term type).
- Turning every type into a stereotype of one generic page moves folder,
  prefix, lifecycle and the per-type field checks onto the stereotype. That
  renames "type" without removing anything.

## Proposal 1: define type

**Type.** A kind of page the wiki stores. Each type has its own folder,
template, ID prefix, lifecycle, field set and relations. A page's type is
fixed for its whole life: changing it gives the page a new ID and a new file,
and its links have to be migrated.

## Proposal 2: define stereotype

**Stereotype.** An optional sub-kind within one type that changes which
fields, rules or body sections apply to a page. Pages of one type share their
folder, ID sequence and relations whatever their stereotype. A page with no
stereotype is a valid page of that type. A page can gain, change or lose its
stereotype by editing one field, and keeps its ID.

A sub-kind that only classifies pages, without changing what applies to them,
is an ordinary enum field such as `kind` or `category`, not a stereotype.

Both definitions belong in `_system/metamodel/meta-metamodel.md`.

## Proposal 3: name the plain term

A domain term without a stereotype is a **plain term**: a business or
technical word with a definition, which the app does not store. Most terms
are plain; all 24 in this wiki are, today. Entity, value object and sum type
are for the terms that also carry structure (attributes, UML relationships),
and only those appear in the entity diagram.

"Plain term" names the empty case; the field stays empty. It is not a fourth
value `stereotype: term`, which would require a kind on every entry, the
option DR-039 did not choose. The name goes into the domain-term type page
(`_system/metamodel/types/type-domain-term.md`) and the template comment in
`_templates/domain-term.md`.

## Open point: deployment node

Today three types have stereotypes: goal (vision, objective), domain term
(entity, value-object, sum-type) and deployment node (environment, host,
container, service). Goal and domain term meet the definition in proposal 2:
the goal template has separate vision and objective sections, and the lint
ties `attributes`, `parent` and `source-of-truth` on domain terms to the
stereotype. The deployment-node stereotype seems only to change the shapes in
the deployment diagram. If so, it is a classification and could become an
ordinary `kind` field. The dashboard code has not been checked for readers of
it.
