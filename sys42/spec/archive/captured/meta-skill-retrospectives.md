# Projektkonventionen in Systems42 und Skill-Retros in Meta

Aus dem Chat vom 6. Dezember 2026.

## Projektkonventionen in Systems42

Jedes Systems42-Projekt soll eigene Regeln für die Arbeit mit den Skills in einer Markdown-Datei festhalten können. Der Agent liest die Konventionen des aktuellen Projekts vor jedem Lauf und wendet die Regeln an, die für diesen Lauf gelten. Die Regeln dürfen die gemeinsame Methode ergänzen oder von ihr abweichen. Bei einer Abweichung nennt die Projektregel die zugrunde liegende Entscheidung oder Constraint.

Projektkonventionen bleiben beim Methodensync erhalten. Beim Anlegen eines anderen Projekts werden die Konventionen des Ausgangsprojekts nicht übernommen.

Diese Fähigkeit existiert bereits. [AGENTS.md](../AGENTS.md#conventions) beschreibt, wie der Agent `custom/conventions.md` liest und welchen Vorrang die Regeln dort haben. Die [Projekttests](../_system/scripts/test-new-project.sh) prüfen, dass ein Sync die Datei des Zielprojekts erhält und ein neues Projekt die Datei des Ausgangsprojekts nicht übernimmt. [atrium](https://github.com/isaqb-org/atrium/blob/main/custom/conventions.md) nutzt die Datei für seine Sprachregeln und eine Ausnahme für die öffentliche Website.

## Skill-Retros in Systems42 Meta

Am Ende eines abgeschlossenen Systems42-Skill-Laufs lädt der Agent den Menschen zu einer kurzen Retrospektive ein. Wenn an dem Lauf mehrere Skills beteiligt waren, gibt es eine gemeinsame Einladung, die alle beteiligten Skills nennt. Die Regel gilt ausschließlich für Systems42 Meta und bleibt beim Anlegen oder Synchronisieren anderer Projekte in Meta.

In der Retro schauen Mensch und Agent gemeinsam auf den Lauf zurück. Sie besprechen zum Beispiel, was Capture missverstanden hat oder wo Implement einen Fehler gemacht hat. Aus einer konkreten Erkenntnis kann automatisch ein Issue entstehen, das die Grundlage für eine Änderung am betroffenen Skill bildet. So fließen Erfahrungen aus der täglichen Arbeit in Systems42 Meta laufend in die Skills ein.
