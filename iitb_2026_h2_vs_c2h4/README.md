# Combustion Regimes in a Strut-Based Scramjet: H₂ vs C₂H₄

**Poster, Joint UK–India Conference on Innovations in Combustion and Energy Transition Technologies, IOP London and IIT Bombay, 3–4 December 2026**

Prachi Jindal, Kumari Ambe Verma, Avinash Gorakala, Vinod Narayanan · Department of Mechanical Engineering, IIT Gandhinagar

📄 [Poster (PDF)](poster/IITB_Poster_Final.pdf) · 📝 [Abstract (PDF)](abstract/IITB_Abstract.pdf) · ➗ [Equations (PowerPoint)](docs/IITB_Poster_Equations.pptx)

![Temperature: H₂ vs C₂H₄](figures/Fig05_Temperature_Panel.png)

## What this study does

Hydrogen and ethylene are injected from the base of a strut, parallel to Mach 2 air, in the DLR scramjet combustor at the **same global equivalence ratio, φ ≈ 0.32**. The study compares ignition, flame holding, combustor performance and combustion regime (Takeno flame index), using 2-D steady RANS in ANSYS Fluent 2024 R2.

## Key results

| | H₂ | C₂H₄ |
|---|---|---|
| Ignition | Auto-ignites | No auto-ignition; ignited by a temporary 2000 K patch |
| Flame holding | Anchored at strut base | 300 K fuel: lifts to x ≈ 195 mm and blows out · 600 K fuel: anchored |
| Heat-release onset | ≈ 675 K | ≈ 1275 K |
| Mean wall-pressure rise (60–290 mm) | +30 % | +22 % (600 K fuel) |
| Exit total-pressure loss | 14.7 % | 14.9 % |
| Combustion efficiency | – | 60 % |
| Combustion regime | – | 93 % non-premixed, 7 % premixed |

**Take-home:** a strut wake alone holds H₂ easily, but C₂H₄ needs fuel pre-heating, a stronger jet (higher momentum flux ratio J) or a longer residence time.

<p align="center">
  <img src="figures/Fig10_Wall_Pressure.png" width="49%" alt="Wall pressure">
  <img src="figures/Fig12_HRR_vs_T.png" width="49%" alt="Heat release vs temperature">
</p>

![Takeno flame index](figures/Fig13_C2H4_Flame_Index.png)

## Method

| Item | Setting |
|---|---|
| Solver | ANSYS Fluent 2024 R2, 2-D steady RANS, density-based, AUSM, second order |
| Turbulence | SST k–ω |
| Chemistry | One global step per fuel, finite-rate/eddy-dissipation. H₂: A = 9.87×10⁸, Eₐ = 3.1×10⁷ J/kmol. C₂H₄ (Westbrook–Dryer): A = 1.125×10¹⁰, Eₐ = 1.256×10⁸ J/kmol |
| Air inlet | Mach 2, p₀ = 7.82 bar, T₀ = 1500 K, vitiated air (Y_O₂ 0.232, Y_H₂O 0.032) |
| Fuel slot (1 mm) | H₂ 210 kg/m²s, 300 K (J ≈ 0.45) · C₂H₄ 487 kg/m²s, 300 K or 600 K (J ≈ 0.27 / 0.38) |
| Grid study | Coarse 21,290 · medium 43,930 · fine 82,275 cells; medium vs fine: 0.06 % peak, 0.55 % mean wall pressure |
| Validation | DLR H₂ experiment (Mach 2, 340 K, 1 bar): wall-pressure MAE 0.28 bar over 17 points; shock pattern and flame shape match the shadowgraphs |

![Experiment vs CFD](figures/Fig03b_Exp_vs_CFD_Flow.png)

## Folder contents

```
iitb_2026_h2_vs_c2h4/
├── poster/      final A0 poster (PDF)
├── abstract/    submitted abstract (PDF)
├── docs/        all equations as editable PowerPoint equations
├── figures/     Fig01–Fig13 in poster order; optional/ = extra contours and plots
└── data/
    ├── experiment/      digitised DLR experimental data
    └── fluent_exports/  Fluent XY plots (.xy), surface-integral reports (.srp), cell data (.csv)
```

## Data file guide

| Prefix | Case |
|---|---|
| `grid_*` | Grid study, non-reacting H₂ at DLR inflow (coarse, medium, fine) |
| `val_h2_reacting_*` | Validation, reacting H₂ at DLR inflow |
| `h2_*` | H₂ at φ ≈ 0.32, T₀ = 1500 K, non-reacting and reacting |
| `c2h4_300K_*` | C₂H₄ at φ ≈ 0.32 with 300 K fuel: non-reacting and blow-out |
| `c2h4_600K_reacting_*` | C₂H₄ at φ ≈ 0.32 with 600 K fuel, reacting (held flame) |

`*_p0_lines.srp` hold mass-weighted total pressure on lines at x = 80, 100, 125, 150, 200, 250 and 290 mm (Fluent names line-9 to line-15). Positions in `.xy` files are in metres; pressures in Pa.

## Future work

Injection-pressure (J) sweep at fixed fuel temperature, mixing efficiency and H₂ flame index at φ = 0.32, and a cavity or H₂ pilot to hold unheated C₂H₄.

## References

1. W. Waidmann et al., *Space Technology* 15 (1995) 421–429.
2. M. Oevermann, *Aerospace Science and Technology* 4 (2000) 463–480.
3. N. Yokev et al., *Journal of Propulsion and Power* 37 (2021) 584–594.
4. P. P. Nair, J. P. Ananthu, V. Narayanan, *Physics of Fluids* 36 (2024) 086114.
5. C. K. Westbrook, F. L. Dryer, *Combustion Science and Technology* 27 (1981) 31–43.
6. H. Yamashita, M. Shimada, T. Takeno, *Proc. Combustion Institute* 26 (1996) 27–34.
