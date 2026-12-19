---
id: CON-006
type: constraint
title: Systems42 carries the helix logo
status: draft
created: 2026-11-26
updated: 2026-12-19
sources: ["[[SRC-040-systems42-logo]]"]
related: ["[[DR-024-graphical-brand-requirements]]", "[[QR-005-the-brand-is-legible]]", "[[ISS-021-final-wordmark]]", "[[STK-008-founders-and-maintainers]]", "[[CON-002-open-source]]"]
tags: [constraint, brand]
aliases: ["systems42 logo", "helix logo", "systems42 brand"]
category: organizational
---

# Systems42 carries the helix logo

> follows [[DR-024-graphical-brand-requirements|DR-024]]: the brand mandate as a Constraint, its measurable quality as [[QR-005-the-brand-is-legible|QR-005]], the files as a captured source in the archive.

**Constraint.** Every appearance of Systems42 carries the helix logo: the
website systems42.org (masthead, footer, favicon, flyers, link preview), this
wiki's dashboard, and the Systems42 Dashboard as a product, whose shipped brand
is the helix since 2026-11-26. There is no exception.

- **The logo.** Two strands, green (req42) and blue (arc42), wind upwards as a
  helix, taper and lean 10° to the right. The feet stand on the base line; at
  the top the strands meet in points. In the favicon they end straight, because
  fine points vanish at 16 px.
- **The colours.**

  | Part | light | dark |
  |------|-------|------|
  | Green (req42) | `#0f7f66` | `#199c7e` |
  | Blue (arc42) | `#1667c4` | `#3a86e6` |

  The dark version is for dark backgrounds, the light version for light ones.
- **The canonical files** are those of [[SRC-040-systems42-logo|SRC-040]] in
  `sys42/spec/archive/captured/systems42-logo/`: `mark-light.svg`, `mark-dark.svg`,
  `favicon.svg`, `favicon-dark.svg` and their PNGs. Every other copy — this
  wiki's `sys42/method/brand/`, the dashboard's shipped brand `brands/systems42/`, the
  website's `assets/img/` — is byte-identical to them. A new logo arrives as a
  new source here first, then in the copies.
- **Rules.**
  1. The shape and colours of the logo are not changed, redrawn, mirrored or
     recoloured.
  2. The favicon is the light version, on light and dark tab bars.
  3. The Apple touch icon shows the favicon on white, because iOS fills
     transparency with black.
  4. **Provisional:** the wordmark is "systems42" in lower case, set in
     Bricolage Grotesque Bold, with "42" in the logo's green. This holds until
     the wordmark is final ([[ISS-021-final-wordmark|ISS-021]]).
  5. The colours stay as they are: the green foot stands on the right, the blue
     one on the left. The logo reads as green left, blue right, because the large
     lower green bow swings out to the left.
  6. Colour palettes derived from the logo, such as the website's, start from
     the hue of the logo colours. Every text then meets
     [[QR-005-the-brand-is-legible|QR-005]].

**Rationale / origin.** Set by Peter Gerstbach, one of the
[[STK-008-founders-and-maintainers|founders and maintainers]], on 2026-11-26
([[SRC-040-systems42-logo|SRC-040]]). The dashboard's maintainer adopted it as
the shipped brand the same day ([systems42-dashboard#225](https://github.com/systems42-org/systems42-dashboard/pull/225)).

**Impact.** Rules out other marks for Systems42 and changes to the logo outside
a new source. Forces byte-identical copies wherever the logo is shown, and
legible colours ([[QR-005-the-brand-is-legible|QR-005]]). The website's
masthead wordmark is still set in Atkinson Hyperlegible and deviates from rule 4
until the wordmark is final ([[ISS-021-final-wordmark|ISS-021]]).
