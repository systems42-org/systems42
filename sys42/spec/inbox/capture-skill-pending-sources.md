# Capture-Skill: Anstehende Raw-Quellen mit in Betracht ziehen

*Von: Peter Gerstbach, 13.10.2026*

## Problem

Bei der Erfassung der Meeting-Minutes vom 12.10.2026 (SRC-007, u. a.
Requirements-Hierarchie, Epic → Feature → Story als konfigurierbare
Achse) lag gleichzeitig bereits `raw/backlog-requirements.md` im
Inbox — eine Anforderungsquelle vom selben Autor, die im Kern dasselbe
Thema behandelt (hierarchische, konfigurierbare Backlog-Strukturierung,
Use-Case- vs. Epic/Feature/Story-Achse, Verknüpfung mit arc42-Bausteinen).
Der Capture-Skill hat diese Überschneidung ignoriert und die neue Quelle
isoliert erfasst.

## Anforderung

Der Capture-Skill soll **vor** dem Erfassen einer neuen Quelle kurz alle
weiteren noch nicht erfassten Dateien im `raw/`-Inbox überfliegen
(Titel und Grobthema genügen — kein vollständiges Erfassen). Liegt dort
eine Quelle, die plausibel dasselbe Thema oder denselben Domänenbereich
behandelt wie die zu erfassende Quelle, soll der Skill das dem Menschen
aktiv melden und **fragen**, ob diese(s) betroffene(n) Material mit
berücksichtigt oder gemeinsam erfasst werden soll.

Der Mensch entscheidet (siehe CON-001); der Skill schlägt nur vor und
fragt nach. Wird abgelehnt oder nicht geantwortet, wird die gefundene
Quelle wie bisher ignoriert und bleibt im Inbox.

## Bezug zu anderen Anforderungen

- Ergänzt die Capture-Skill-Anforderungen aus dem Teammeeting 12.10.2026
  (SRC-007, Abschnitt „Capture-Skill": Transkript-Verarbeitung,
  Filterfunktion, temporäre Speicherung).
- Konkreter Auslöser: Überschneidung zwischen SRC-007
  (Requirements-Hierarchie) und `raw/backlog-requirements.md`.
