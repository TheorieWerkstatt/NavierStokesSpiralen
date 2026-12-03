# Sigmoid-Sättigung und gedämpfte Verdopplungsspiralen
*(Sigmoid Saturation and Damped Doubling Spirals – Formal Verification)*

[![DOI](https://zenodo.org)](https://doi.org)

## Abstract (Deutsch)

Diese Arbeit untersucht die geometrische und analytische Struktur gedämpfter Wachstums- und Wirbelprozesse im Kontext der Navier-Stokes-Gleichungen. Mithilfe des interaktiven Theorembeweisers **Lean 4 (Mathlib)** werden globale Sigmoid-Symmetrien, strikte Sättigungsschranken zur Vermeidung von Singularitäten (*Blow-ups*) sowie exakte Skalierungs- und Schnittpunktgesetze logarithmischer Verdopplungs- und Volltaktspiralen formal verifiziert.

## Abstract (English)

This work investigates the geometric and analytical structure of damped growth and vortex processes in the context of the Navier-Stokes equations. Using the interactive theorem prover **Lean 4 (Mathlib)**, global sigmoid symmetries, strict saturation bounds preventing singularities (*blow-ups*), and exact scaling and intersection laws of logarithmic doubling and full-cycle spirals are formally verified.

## Formale Verifikation (Lean 4)

Die Datei [`NavierStokesSpiralen.lean`](NavierStokesSpiralen.lean) enthält den vollständigen maschinengestützten Beweis aller 8 Hauptsätze in **Lean 4** und **Mathlib**:

1. **Globale Sigmoid-Symmetrie:** Gegenläufige Energie-Kurven ergänzen sich exakt zu $f(x) + g(x) = 1$.
2. **Gemeinsamer Wendepunkt:** Nachweis des linearen Gleichgewichts im Zentrum $(0, 0{,}5)$.
3. **Natürliche Sättigung (Kein Blow-up):** Strikte Beschränkung der Energieaufnahme auf das offene Intervall $(0, 1)$.
4. **Exakte Quadratverdopplung:** Energie-Skalierung über die Seitenlänge $a \cdot \sqrt{2}$.
5. **Halbtakt-Spirale ($180^\circ = \pi$):** Kontrollierte Verdopplung der Quadratfläche nach einer halben Umdrehung.
6. **Volltakt-Spirale ($360^\circ$):** Herleitung des Kepler-Faktors $\sqrt{\Phi}$ nach einer vollen Umdrehung.
7. **Schnittpunkt-Theorem:** Exakte Bestimmung des Winkels $\varphi_{\text{Treffer}}$, an dem die Volltakt-Spirale die Würfelverdopplung ($r^3 = 2$) schneidet.
8. **Universelle Ableitung nach außen:** Strenges Wachstum des Spiralradius für alle Steigungswinkel $\alpha \in (0, \pi/2)$ und Ausschluss von $r = 0$.

## Einordnung & CFD-Benchmark

Das reduzierte analytisch-geometrische Modell ergänzt klassische CFD-Verfahren, indem es fundamentale Stabilitätsprinzipien exakt und ohne Rundungsfehler beweist. Das Skript [`cfd_benchmark_tgv.py`](cfd_benchmark_tgv.py) demonstriert dies am gestörten 2D Taylor-Green-Vortex ($64 \times 64$-Spektralgitter, $\nu = 0{,}001$), wo das Sigmoid-RK4-Prinzip auch bei kritischen Zeitschritten ($\Delta t = 0{,}140$) einen numerischen Absturz verhindert.

![CFD-Benchmark Taylor-Green-Vortex](cfd_benchmark_tgv.png)

| Zeitschritt $\Delta t$ | Löser-Variante | Status (250 Schritte) | Rechenzeit (Gesamt / Schritt) | Energieverlauf $E(t)$ |
| :--- | :--- | :--- | :--- | :--- |
| **$0{,}085$** | Standard RK4-CFD-Löser | Stabil | 1658,07 ms (6,632 ms) | Ungedämpfte Gradienten |
| **$0{,}085$** | **Sigmoid-RK4 (Lean-4-Prinzip)** | **Stabil (Kein Blow-up)** | **1454,18 ms (5,817 ms)** | **$0{,}25506 \rightarrow 0{,}23402$** (physikalisch) |
| **$0{,}140$** | Standard RK4-CFD-Löser | **INSTABIL (Blow-up Schritt 24)** | 136,20 ms (5,675 ms) | Absturz (`NaN` / `Inf`) |
| **$0{,}140$** | **Sigmoid-RK4 (Lean-4-Prinzip)** | **Stabil (Kein Blow-up)** | **1633,22 ms (6,533 ms)** | $0{,}25506 \rightarrow 1{,}61990$ (numerischer Drift) |

```bash
pip install numpy matplotlib
python3 cfd_benchmark_tgv.py
```

## Numerische Verifikation & Visualisierung (Python)

Das begleitende Skript [`verifikation_spiralen.py`](verifikation_spiralen.py) prüft die in Lean 4 bewiesenen Sätze numerisch und erzeugt eine hochauflösende Übersichtsgrafik (`navier_stokes_spiralen.png`) der Sigmoid-Sättigung sowie der Spiral-Schnittpunkte.

```bash
pip install numpy matplotlib
python3 verifikation_spiralen.py
```

## Zitierung (Citation)

Wenn Sie diese Arbeit oder den begleitenden Code in Ihrer Forschung verwenden, nutzen Sie bitte den Button **„Cite this repository“** in der rechten Seitenleiste oder zitieren Sie das Werk wie folgt:

> Duraku, Arton (2026). *Sigmoid-Sättigung und gedämpfte Verdopplungsspiralen – Formale Verifikation* (Version v1.0.2). Zenodo. https://doi.org

## Lizenz (License)

Copyright (c) 2026 Arton Duraku

Dieses Werk (inklusive Texte, Grafiken, Lean-4-Beweise und Python-Code) ist lizenziert unter einer [Creative Commons Namensnennung - Nicht-kommerziell 4.0 International Lizenz (CC BY-NC 4.0)](https://creativecommons.org). Eine kommerzielle Nutzung ist ohne ausdrückliche Genehmigung des Urhebers untersagt.
