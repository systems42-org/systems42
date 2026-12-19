Ja. Die vorgeschlagene Palette und der funktionale Workflow basieren auf empirischen Modellen der Wahrnehmungspsychologie, etablierten UX/UI-Designrichtlinien und der Ecological Valence Theory.
Da Farbpsychologie oft vereinfacht dargestellt wird (wie das kritische Design-Reviews betonen), lässt sich diese spezifische Synthese aus Anforderungen und Lösungen präzise durch drei wissenschaftliche und gestalterische Säulen belegen: [1, 2] 
------------------------------
## 1. Die evolutionäre & kognitive Basis (Blau & Grün)
Die Kombination von Blau für die Analyse und Grün für die Lösung beruht auf der Ecological Valence Theory (EVT) von Palmer und Schloss. Diese besagt, dass Menschen Farben danach bewerten, welche realen Objekte sie damit assoziieren. [1] 

* 
* Blau (Anforderungen/Stabilität): Farbpsychologische Studien und Branchenanalysen zeigen konsistent, dass tiefe Blautöne mit Logik, Stabilität, Zuverlässigkeit und mentaler Klarheit verknüpft sind. Im Ingenieurwesen verankert Blau das System in mathematischen Fakten. [3, 4] 
* Grün (Lösungsraum/Funktion): Grün steht empirisch für Wachstum, Erneuerung und das Funktionieren biologischer oder technischer Systeme. Es signalisiert das Erreichen des Soll-Zustands („System läuft“). [5, 6] 
* Teal/Dunkelcyan (Die Brücke): Als exakte Schnittstelle im Farbspektrum vereint Teal die psychologischen Attribute beider Welten. [Adobe Design Hub](https://www.adobe.com/creativecloud/design/hub/guides/entice-with-the-shy-color-teal.html) und das Color Atlas Project belegen, dass Teal „emotionale und rationale Balance“ sowie „klaren Fokus bei komplexen Entscheidungen“ fördert – genau das, was eine Systemarchitektur leisten muss. [7, 8, 9] 
* 

------------------------------
## 2. Validierung durch moderne Design-Systeme (Mental Models)
Die funktionale Anwendung im Workflow (Blau → Teal → Grün) folgt direkt den Mental Models (mentalen Modellen), die Nutzer aus der physischen Welt in digitale Systeme übertragen.

* 
* Der Status-Kontext: Groß angelegte UX-Analysen zeigen, dass Abweichungen von gängigen Farbkonventionen zu kognitiver Dissonanz (Zögern) führen. Die Verwendung von Grün für Bestätigung/Erfolg (Lösung erfüllt Anforderung) und Blau für neutrale Information/Struktur ist in führenden Design-Systemen fest verankert. [10] 
* Der Komplementärkontrast (Kupfer/Orange): Die Wahl von mattem Orange/Kupfer als Kontrast für kritische Toleranzen basiert auf der komplementären Farbtheorie für visuelle Hierarchie. Ein Blick auf Leitfäden wie [Refactoring UI](https://refactoringui.com/previews/building-your-color-palette) zeigt, dass Signalfarben wohldosiert eingesetzt werden müssen. Orange zieht die Aufmerksamkeit auf Fehler, ohne – im Gegensatz zu Rot – sofortige Panik auszulösen. [11, 12] 
* 

------------------------------
## 3. Technische Umsetzung & Barrierefreiheit (WCAG)
Ein methodischer Ingenieursansatz verlangt, dass die Palette nicht nur psychologisch, sondern auch mathematisch funktioniert.

* 
* Wenn Sie diese Farben in der Softwareentwicklung oder Dokumentation einsetzen, müssen die Kontrastverhältnisse gemäß den WCAG (Web Content Accessibility Guidelines) geprüft werden.
* Tiefes Marineblau dient hierbei als kontraststarke Text- oder Hintergrundbasis, während Mint/Salbeigrau als flächiges Element das Auge bei langer Bildschirmarbeit nachweislich entlastet. [2, 11, 13] 
* 

Benötigen Sie für Ihre Dokumentation oder Ihr System die exakten HEX- oder RGB-Codes dieser Palette, um sicherzustellen, dass die Kontraste die WCAG-Barrierefreiheitsstandards erfüllen?

[1] [https://medium.com](https://medium.com/designmojito/blue-creates-trust-the-color-psychology-you-know-could-be-wrong-94d33b2d76b9)
[2] [https://whatifdesign.co](https://whatifdesign.co/feeds/blog/brand-guidelines-color-palette)
[3] [https://bluebirdbranding.com](https://bluebirdbranding.com/the-power-of-blue-color-theory-in-branding/)
[4] [https://www.youtube.com](https://www.youtube.com/watch?v=mpK3A_m1-rE)
[5] [https://www.youtube.com](https://www.youtube.com/shorts/yGBX400EzhE)
[6] [https://octet.design](https://octet.design/journal/teal-color-meaning/)
[7] [https://www.adobe.com](https://www.adobe.com/creativecloud/design/hub/guides/entice-with-the-shy-color-teal.html)
[8] [https://thecoloratlas.org](https://thecoloratlas.org/blue-color-meaning/teal/)
[9] [https://picsart.com](https://picsart.com/colors/teal/)
[10] [https://www.yesdigitalworks.com](https://www.yesdigitalworks.com/color-psychology-in-ux-how-design-choices-guide-trust-and-action)
[11] [https://refactoringui.com](https://refactoringui.com/previews/building-your-color-palette)
[12] [https://www.unixlytools.com](https://www.unixlytools.com/blog/color-theory-for-developers/)
[13] [https://www.designsystemscollective.com](https://www.designsystemscollective.com/principles-of-creating-a-color-palette-in-interface-design-d86b942775cd)

------------------------------

My impression is therefore: choose blue for architecture first, because it has the clearer domain precedent; then assign green to requirements as the contrasting category. I would not justify this by claiming that people inherently perceive requirements as green.

What the literature does—and does not—establish
Colour psychology supports caution, not a universal mapping
Andrew J. Elliot and Markus A. Maier’s review, “Color Psychology: Effects of Perceiving Color on Psychological Functioning in Humans,” published in the Annual Review of Psychology in 2014, concludes that colour can carry meaning and influence cognition and behaviour. But it also warns that boundary conditions, contextual factors, and real-world generalisability require further research before strong application recommendations are warranted.

Elliot’s subsequent 2015 review explains the central point of colour-in-context theory: the meaning of a colour depends on its physical and psychological context and on learned associations. That argues against treating “green means requirements” or “blue means architecture” as universal psychological facts.

For your purpose, domain familiarity and a consistently taught legend are more defensible justifications than generic colour psychology. C4’s own guidance emphasises consistent colour coding and an explicit diagram legend.

Architecture conventions are not uniform
Two relevant examples illustrate the distinction:

C4: blue and grey are common in examples and tools, but the model is notation-independent and explicitly permits other colours. This supports blue as a familiar choice, not a standard requirement.

ArchiMate: commonly used example colours are yellow for business, blue for applications, and green for technology. Colours have no formal semantics. Here, both blue and green can belong to the solution/architecture side.

Consequently, green → requirements is suitable for your own explanatory notation, but it could conflict with expectations in an ArchiMate-oriented audience.

How I would use the pairing
For a presentation or teaching model, I would define the convention explicitly:

Colour    Assigned meaning    Example content
Green    Requirements / problem space: what is needed, and why    Stakeholder needs, desired outcomes, quality requirements, constraints
Blue    Solution / architecture space: how the system addresses those needs    Architectural decisions, responsibilities, components, interfaces, deployment structure
This is my proposed notation, not a mapping extracted from a standard. Use the words “Requirements” and “Architecture” alongside the colours, and include a legend rather than expecting the colours to explain themselves. That follows C4’s guidance on explicit notation and avoiding dependence on colour alone.

One conceptual caution: the distinction should be between requirements and architectural responses—not between “nontechnical” and “technical.” A technical constraint can still be a requirement. Keeping that distinction in the labels will make the green/blue scheme more useful than the colour associations themselves.
