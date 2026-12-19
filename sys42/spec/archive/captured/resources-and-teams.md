# Resources & Teams in Systems42

Systems42 should let product owners record what their project has available
so they can plan within its budget, time, infrastructure, and team capacity.
The Systems42 specification should record this capability as a functional
requirement.

## Systems42 specification

R4 (Resources & Teams) holds one `resource` page per resource. Each page has
a kind: budget, time, team, infrastructure, or other.

- An approved budget can record an amount, a unit, and the period it covers.
- A fixed project deadline is a time resource and can record just an end date.
- A team can record its capacity and availability and link to existing
  stakeholder pages for members who are stakeholders.
- A resource can be described in prose when its quantity or dates are unknown.
  Systems42's maintainer funding is the first example. The source describes
  how the project is funded without specifying an amount or period.

Record `amount` and `unit` together when the quantity is known. Capture
available capacity and time limits in R4 (Resources & Teams). Capture rules
that restrict the choice of solutions, such as a prohibition on paid
third-party services, in C3 (Constraints).

## Sources

- https://github.com/systems42-org/meta/issues/100
- https://github.com/systems42-org/meta/issues/100#issuecomment-7343809925
- Systems42's original “Assets & Team” note, recorded as SRC-003.
