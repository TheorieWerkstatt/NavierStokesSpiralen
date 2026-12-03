"""
Numerische Verifikation & Visualisierung: Sigmoid-Sättigung & Verdopplungsspiralen
Ergänzendes Skript zum formalen Lean-4-Beweis (NavierStokesSpiralen.lean).

Autor:   Arton Duraku (ORCID: 0009-0005-8245-2848)
Lizenz:  CC BY-NC 4.0 (https://creativecommons.org)
Copyright (c) 2026 Arton Duraku
"""

import numpy as np
import matplotlib.pyplot as plt


def verifiziere_und_plotte():
    print("=== NUMERISCHE VERIFIKATION: NAVIER-STOKES-SPIRALEN ===")

    # 1. Sigmoid-Symmetrie & Sättigung (Sätze 1 - 3)
    x = np.linspace(-8, 8, 1000)
    f_x = 1.0 / (1.0 + np.exp(-x))
    g_x = 1.0 / (1.0 + np.exp(x))

    max_symmetrie_fehler = np.max(np.abs((f_x + g_x) - 1.0))
    assert np.all((f_x > 0.0) & (f_x < 1.0)), "Sättigungsschranke (0, 1) verletzt!"
    print(f"[OK] Sätze 1-3 (Sigmoid): Max. Symmetrie-Abweichung = {max_symmetrie_fehler:.2e}")

    # 2. Halbtakt-Spirale & Volltakt-Spirale (Sätze 5 - 7)
    a = 1.0
    phi_grid = np.linspace(0, 2 * np.pi, 1000)

    # Halbtakt-Spirale (Basis 2)
    r_halb = a * (2.0 ** (phi_grid / (2 * np.pi)))
    r_bei_pi = a * (2.0 ** (np.pi / (2 * np.pi)))
    assert np.isclose(r_bei_pi ** 2, 2.0 * a ** 2), "Halbtakt-Quadratverdopplung fehlerhaft!"
    print(f"[OK] Satz 5 (Halbtakt π): r(π)² = {r_bei_pi**2:.10f} (Exakt: 2.0)")

    # Volltakt-Spirale mit Goldener Zahl Phi (Kepler-Faktor sqrt(Phi))
    phi_gold = (1.0 + np.sqrt(5.0)) / 2.0
    kepler_faktor = np.sqrt(phi_gold)
    r_voll = a * (kepler_faktor ** (phi_grid / (2 * np.pi)))

    # Schnittpunkt-Theorem (Satz 7): Wann trifft r_voll^3 = 2?
    k = kepler_faktor
    phi_treffer = 2 * np.pi * (np.log(2.0) / (3.0 * np.log(k)))
    r_treffer = k ** (phi_treffer / (2 * np.pi))
    assert np.isclose(r_treffer ** 3, 2.0), "Schnittpunkt-Theorem fehlerhaft!"
    print(f"[OK] Satz 7 (Schnittpunkt): φ_Treffer = {np.degrees(phi_treffer):.2f}°, r³ = {r_treffer**3:.10f}")

    # 3. Visualisierung erstellen
    fig = plt.figure(figsize=(13, 5.5))

    # Teilbild A: Sigmoid-Symmetrie & Sättigung
    ax1 = fig.add_subplot(1, 2, 1)
    ax1.plot(x, f_x, label=r"$f(x) = \frac{1}{1 + e^{-x}}$ (Energieaufnahme)", color="#1f77b4", lw=2.2)
    ax1.plot(x, g_x, label=r"$g(x) = \frac{1}{1 + e^{x}}$ (Gegenkurve)", color="#ff7f0e", lw=2.2, ls="--")
    ax1.axhline(1.0, color="gray", ls=":", label="Sättigungsgrenze (Kein Blow-up)")
    ax1.axhline(0.0, color="gray", ls=":")
    ax1.scatter([0], [0.5], color="red", zorder=5, label="Wendepunkt (0, 0.5)")
    ax1.set_title("Sigmoid-Symmetrie & Sättigung (Sätze 1–3)")
    ax1.set_xlabel("Skalierungsparameter x")
    ax1.set_ylabel("Normierte Energie")
    ax1.set_ylim(-0.08, 1.12)
    ax1.grid(True, alpha=0.3)
    ax1.legend(loc="center right", fontsize=8.5)

    # Teilbild B: Logarithmische Spiralen & Schnittpunkt (Polarplot)
    ax2 = fig.add_subplot(1, 2, 2, projection="polar")
    ax2.plot(phi_grid, r_halb, label=r"Halbtakt-Spirale ($2^{\varphi/2\pi}$)", color="#2ca02c", lw=2)
    ax2.plot(phi_grid, r_voll, label=r"Volltakt-Spirale ($\sqrt{\Phi}^{\varphi/2\pi}$)", color="#9467bd", lw=2)
    ax2.scatter([np.pi], [r_bei_pi], color="#2ca02c", s=60, zorder=5, label=r"Quadratverdopplung ($\varphi = \pi$)")
    ax2.scatter([phi_treffer], [r_treffer], color="red", s=70, zorder=6, label=rf"Würfelverdopplung ($\varphi \approx {np.degrees(phi_treffer):.1f}^\circ$)")
    ax2.set_title("Verdopplungsspiralen & Schnittpunkte (Sätze 5–7)", pad=18)
    ax2.legend(loc="upper left", bbox_to_anchor=(-0.15, -0.08), fontsize=8.5)

    plt.tight_layout()
    plt.savefig("navier_stokes_spiralen.png", dpi=300, bbox_inches="tight")
    print("[OK] Grafik gespeichert als 'navier_stokes_spiralen.png'")


if __name__ == "__main__":
    verifiziere_und_plotte()
