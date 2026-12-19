# Dashboard shut down in Firefox although the page was open

Observed 2026-10-18 by Peter Gerstbach.

## What happened
The dashboard stops itself once no browser has it open anymore (self-shutdown
via heartbeat, see DR-022). In Firefox it kept shutting down even though a
dashboard page was still open.

Cause: when going Back (or Forward) in the browser, Firefox shows the previous
page from its back-forward cache instead of loading it again. The page we just
left had already told the server "I'm leaving", but the page shown again never
said "I'm still here". After a few seconds the server assumed nobody was
watching and shut down.

Chrome did not show the problem in daily use, so it went unnoticed.

Fixed in the dashboard on branch `dashboard-bfcache-heartbeat` (the page now
reports itself again when it is restored from that cache).

## What we want
We want a quality requirement that the dashboard supports current browsers —
at least the current versions of Firefox, Chrome/Edge and Safari — and behaves
the same in all of them, including the self-shutdown. It was only luck that
this was found; a requirement would make "test in more than one browser" part
of what we check.

Open points:
- Which browsers and versions count as "current"?
- How do we check it (manual check before a release, automated tests)?
