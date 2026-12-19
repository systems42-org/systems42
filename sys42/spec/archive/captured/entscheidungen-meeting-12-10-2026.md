# Entscheidungen Teammeeting systems42/meta
*Teilnehmer: Gernot Starke, Peter Gerstbach, Peter Hruschka*
*Datum: 12.10.2026*

---

## Requirements-Hierarchie
- Einführung einer 3-4-stufigen Hierarchie für Requirements.
- Konfigurierbare Terminologie:
  Nutzer können pro Projekt/Instanz wählen zwischen:
  - Epic → Feature → Story
  - Use Case → Activity → Subactivity
  - Bounded Context → ...
  - oder andere Begriffe (z. B. für iSAQB-Anforderungen).
- Verknüpfung mit Architektur:
  Jede Hierarchie-Ebene kann mit Architektur-Bausteinen (z. B. Dashboard als Baustein) verknüpft werden.
- Flexibilität:
  Die Hierarchie ist nicht in Stein gemeißelt – Ebenen können später angepasst werden.

---

## Decision Records (Entscheidungsprotokollierung)
- Zusammenführung von ADRs und Business Decisions in einer gemeinsamen Kategorie "Decisions" (unter `Commons/System`).
- Typisierung:
  - Architecture Decision
  - Business Decision
  - Unknown/Undefined (für unklare Fälle).
- Aktion:
  Bestehende ADRs werden überprüft und ggf. in Requirements umgewandelt (da viele ADRs tatsächlich Requirements sind).
- Begründung:
  Die Unterscheidung zwischen Architektur- und Business-Entscheidungen ist oft schwierig und nicht immer relevant.

---

## Arbeitsprozess & Tooling
- "Drink Your Own Champagne":
  System42 soll für die eigene Entwicklung genutzt werden.
- Draft-Status:
  Alle neuen Inhalte werden zunächst als Draft markiert – der Status wird vorerst ignoriert.
- Branching-Strategie:
  - Für individuelle Experimente: Branches sind okay.
  - Für Koordination: Direkt auf Main arbeiten (Merge nach Absprache).
- Keine IDs für Requirements:
  Requirements sollen baumartig strukturiert sein – IDs sind nicht notwendig (außer möglicherweise für Decisions).

---

## Neue Anforderungen

### Dashboard
| **Anforderung** | **Details** | **Priorität** | **Status** |
|----------------|------------|--------------|------------|
| **Konfigurierbare Anzeige** | Nutzer können einstellen, was im Dashboard angezeigt wird. | Hoch | **Bereits implementiert** |
| **Grafische Darstellung** | Hierarchien visualisieren (z. B. Use Case-Diagramme, Detaildiagramme für ausgewählte Elemente). | Hoch | Offen |
| **Filterfunktionen** | Querverweise und Metainformationen ausblenden für bessere Lesbarkeit (z. B. eckige Klammern in Requirements). | Hoch | Offen |
| **Persistenz** | Einstellungen in Datenbank speichern (derzeit nur Browser-Cookie). | Mittel | Offen |

---

### Architekturintegration
| **Anforderung** | **Details** | **Priorität** |
|----------------|------------|--------------|
| **Bausteinsicht Ebene 1** | Grobe Architekturentscheidungen festhalten (z. B. Dashboard als Baustein). | Hoch |
| **Verknüpfung mit Requirements** | Architektur-Elemente mit Requirements verknüpfen. | Hoch |
| **KI-Nutzung** | KI soll Architekturinformationen für Code-Generierung nutzen können. | Mittel |

---

### Capture-Skill
| **Anforderung** | **Details** | **Priorität** |
|----------------|------------|--------------|
| **Transkript-Verarbeitung** | Capture-Skill für Meeting-Transkripte. | Hoch |
| **Filterfunktion** | Sensible Daten (z. B. Kundendaten) vor der Persistierung herausfiltern. | Hoch |
| **Temporäre Speicherung** | Option, bestimmte Inhalte nicht dauerhaft zu speichern (z. B. für vertrauliche Meetings). | Mittel |

---

### Konsistenzprüfung
| **Anforderung** | **Details** | **Priorität** |
|----------------|------------|--------------|
| **Prüfregeln** | Implementierung von Regeln für Konsistenz zwischen Elementen. | Mittel |
| **LLM-Vorschläge** | KI sollte Konsistenzvorschläge machen (z. B. "Diese Requirements könnten zusammenpassen"). | Mittel |

---

### Semantic Anchors
| **Anforderung** | **Details** | **Priorität** |
|----------------|------------|--------------|
| **Library** | Sammlung von Semantic Anchors (z. B. SMART, PEM) für LLM. | Mittel |
| **Nutzung** | LLM kennt diese Begriffe bereits – sie müssen nicht neu erklärt werden. | Mittel |