# Numerical Investigation of Flow Dynamics in a Scramjet Combustor

**Hydrogen validation and ethylene combustion in the DLR strut-injector scramjet, using 2-D RANS CFD in ANSYS Fluent 2024 R2.**

Prachi Jindal · IIT Gandhinagar, Department of Mechanical Engineering
Supervisors: Dr. Ambe Verma and Prof. Vinod Narayanan

📄 [Final report (PDF)](report/Scramjet_Research_Report.pdf) · 🖼️ [Poster (PDF)](poster/Scramjet_Poster.pdf)

![Run E static temperature](figures/readme/c_e_T.png)


## 🆕 Follow-up work: H₂ vs C₂H₄ combustion regimes (IIT Bombay, Dec 2026)

Poster at the Joint UK–India Conference on Innovations in Combustion and Energy Transition Technologies (IOP London and IIT Bombay, 3–4 Dec 2026). H₂ and C₂H₄ at the same φ ≈ 0.32 with T₀ = 1500 K inflow: H₂ auto-ignites and anchors at the strut, while C₂H₄ blows out with 300 K fuel and holds only with 600 K fuel (η_c = 60 %, 93 % non-premixed). Includes a three-level grid study, shadowgraph validation, flame index and full Fluent exports.

👉 **[iitb_2026_h2_vs_c2h4/](iitb_2026_h2_vs_c2h4/README.md)** · [Poster (PDF)](iitb_2026_h2_vs_c2h4/poster/IITB_Poster_Final.pdf)

---

## About the project

A scramjet burns fuel in air that is moving at supersonic speed, so the fuel has only a fraction of a millisecond to mix, ignite and burn. This project simulates the well-known **DLR strut-injector combustor**: Mach 2 air, with fuel injected from the base of a wedge-shaped strut.

The work had three tasks:

1. **Validate** the CFD model against the DLR hydrogen experiments (Waidmann et al. 1995; Oevermann 2000), first without and then with combustion.
2. **Switch the fuel to ethylene (C₂H₄)**, a denser hydrocarbon that is easier to store, and simulate non-reacting and reacting flow in the same geometry.
3. **Analyse performance**: mixing efficiency, total-pressure loss, heat release and flame regime (Takeno flame index).

## Key results

| What | Result |
|---|---|
| H₂ non-reacting validation | Peak wall pressure 1.95 bar at 87 mm vs 1.94 bar at 85 mm (experiment); mean absolute error 0.27 bar over 17 points |
| H₂ reacting validation | Flame anchors at the strut base in both shear layers, as in the experiment; peak T over-predicted by 500–800 K (1-step chemistry) |
| C₂H₄ non-reacting | Stoichiometric mixture reached 30 mm behind the strut base; shock pattern almost unchanged (0.8 % mean difference from air-only) |
| C₂H₄ reacting | Pure ethylene did not hold a flame (Runs A–C); stable flame only with a **20 % H₂ pilot** (Run E) |
| Wall pressure (Run E) | Mean lower-wall pressure 1.06 → 1.35 bar (**+27 %**) |
| Mixing efficiency | 61.9 % at x = 80 mm, **100 %** from x = 100 mm (33 mm behind the strut base) |
| Total-pressure loss at exit | 14.6 % non-reacting → 16.0 % reacting |
| Flame regime (Takeno) | About **95 % of heat release is non-premixed** (diffusion flame) |

<p align="center">
  <img src="figures/readme/e_wallp.png" width="49%" alt="Wall pressure">
  <img src="figures/readme/perf.png" width="49%" alt="Mixing efficiency and pressure loss">
</p>

![Takeno flame index](figures/readme/c_fi.png)

## Method in brief

| Item | Setting |
|---|---|
| Geometry | DLR combustor, 2-D planar, x = −42 to 298 mm, 50 mm high, top wall diverging 3° from x = 58 mm; 32 mm wedge strut (12°), 1 mm fuel slot at x = 67 mm |
| Mesh | 42,456 quad-dominant cells; 0.8 mm global, 0.2 mm on the strut; 15 inflation layers, first cell 0.01 mm |
| Solver | Density-based, implicit, steady; AUSM flux; least-squares gradients; first then second order |
| Turbulence | SST k–ω |
| Chemistry | H₂: 1-step, finite-rate/eddy-dissipation · C₂H₄: 2-step Westbrook–Dryer, finite-rate/no TCI (+ H₂ step for the pilot) |
| Air inlet | Validation: Mach 2, 340 K, 1 bar (T₀ = 612 K, p₀ = 7.82 bar) · Reacting C₂H₄: Mach 2, T₀ = 1500 K |
| Fuel | H₂ sonic, 116 kg/m²s · C₂H₄ 0.122 kg/s per m · Run E: 80 % C₂H₄ + 20 % H₂ by mass, T₀ = 700 K |

![Computational domain](figures/readme/geometry.png)

All settings, boundary conditions and the run history are in the [report](report/Scramjet_Research_Report.pdf).

## What I did, step by step

1. **Literature and data.** Studied the DLR experiment (Waidmann 1995), Oevermann's 2-D simulation (2000), the passive-strut study of Nair et al. (2023) and the ethylene cavity study of Yokev et al. (2021). Digitised 122 experimental points (wall pressure, LDV velocity, CARS temperature) from Oevermann's figures.
2. **Geometry and mesh.** Built the 2-D DLR domain in ANSYS DesignModeler and a 42,456-cell quad-dominant mesh with 15 inflation layers in ANSYS Meshing (`figures/1_setup_and_mesh/`).
3. **Air-only check.** Strut-tip shock, wall reflections and base expansion; compared with oblique-shock theory and Nair et al. (`figures/2_air_only/`).
4. **H₂ non-reacting validation.** Wall pressure compared with the experiment (MAE 0.27 bar) and the shock pattern with the shadowgraph (`figures/3_h2_nonreacting/`).
5. **H₂ reacting validation.** 1-step chemistry with finite-rate/eddy-dissipation and a 2000 K hot patch; flame anchoring, velocity and temperature profiles compared with LDV/CARS data (`figures/4_h2_reacting/`).
6. **C₂H₄ non-reacting.** Same geometry and mesh; mixing length, wall pressure and shock pattern (`figures/5_c2h4_nonreacting/`).
7. **C₂H₄ reacting, Runs A–D.** Two-step Westbrook–Dryer chemistry. Run A (T₀ 612 K), Run B (T₀ 1500 K) and Run C (hotter fuel, no-TCI model) did not hold a flame; Run D (10 % H₂ pilot) held a flame but its files were lost (`figures/6_c2h4_runs_A_to_D/`).
8. **C₂H₄ reacting, Run E (20 % H₂ pilot).** Stable flame from the strut base to the exit; temperature, Mach, pressure, species, wall pressure, centreline, heat of reaction and Takeno flame index (`figures/7_c2h4_runE/`).
9. **Performance analysis (Task 3).** Mixing efficiency with a custom field function, total-pressure loss on seven lines, heat of reaction and the Takeno flame index as a Fluent named expression (`figures/8_performance/`).
10. **Poster and report.** A2 poster and a 13-page final report.

## Repository structure

```
dlr-scramjet-cfd/
├── report/
│   ├── Scramjet_Research_Report.pdf   final report (13 pages)
│   └── latex/                         LaTeX source + figures
├── poster/
│   └── Scramjet_Poster.pdf            A2 poster
├── data/
│   ├── fluent_exports/                wall-pressure, centreline and profile plots (.xy)
│   │                                  and surface-integral reports (.srp) from Fluent
│   └── runE_cell_data.csv             Run E cell data (species, T, heat of reaction)
├── figures/                           results by case (see figures/README.md)
│   ├── 1_setup_and_mesh/
│   ├── 2_air_only/
│   ├── 3_h2_nonreacting/
│   ├── 4_h2_reacting/
│   ├── 5_c2h4_nonreacting/
│   ├── 6_c2h4_runs_A_to_D/
│   ├── 7_c2h4_runE/
│   ├── 8_performance/
│   └── readme/                        images used in this README
├── iitb_2026_h2_vs_c2h4/              follow-up: H₂ vs C₂H₄ poster (IIT Bombay, Dec 2026)
```

The Fluent case and data files are not included because of their size.

## Data file guide

| File | Contents |
|---|---|
| `air_wall_pressure.xy` | Lower-wall static pressure, air only |
| `h2_nonreacting_wall_pressure.xy`, `h2_reacting_wall_pressure.xy` | Lower-wall pressure, H₂ validation cases |
| `h2_reacting_u_centreline.xy`, `h2_reacting_u_profiles.xy`, `h2_reacting_T_profiles.xy` | H₂ reacting velocity and temperature lines |
| `c2h4_nonreacting_wall_pressure.xy`, `c2h4_runB_wall_pressure.xy`, `c2h4_runE_wall_pressure.xy` | C₂H₄ wall pressure: non-reacting, Run B (no flame), Run E (reacting) |
| `c2h4_*_centreline.xy` | Centreline velocity and temperature, non-reacting and Run E |
| `c2h4_nonreacting_p0_lines.srp`, `c2h4_runE_p0_lines.srp` | Mass-weighted total pressure on lines l1–l7 (x = 80, 100, 125, 150, 200, 250, 290 mm) |
| `c2h4_nonreacting_fuel_flow.srp`, `c2h4_nonreacting_yr_flow.srp` | Fuel flow and reacting-fuel (Y_R) flow on lines l1–l7, used for η_m |
| `c2h4_runE_c2h4_flow.srp`, `c2h4_runE_h2_flow.srp` | Unburnt C₂H₄ and H₂ flow on lines l1–l7, Run E |

Positions are in metres in the report's coordinate system (origin on the lower wall, inlet at x = −0.042 m, strut base at x = 0.067 m); pressures are in Pa.

## Poster

<p align="center"><img src="figures/readme/poster_preview.png" width="60%" alt="Poster preview"></p>

## Future work

- Try ethylene with a **one-step global reaction** to see whether it can ignite without the hydrogen pilot.
- A cavity flameholder in place of the hydrogen pilot.
- 3-D or LES simulations.

## References

1. W. Waidmann et al., "Supersonic combustion of hydrogen/air in a scramjet combustion chamber," *Space Technology*, 15(6), 421–429, 1995.
2. M. Oevermann, "Numerical investigation of turbulent hydrogen combustion in a SCRAMJET using flamelet modeling," *Aerospace Science and Technology*, 4, 463–480, 2000.
3. P. P. Nair, A. Suryan, V. Narayanan, "Effect of passive strut angle on the vortical structures and mixing characteristics of scramjet combustor," 2023.
4. Yokev et al., "Impact of fuel injection distribution on flame holding in a cavity-stabilized scramjet," *Journal of Propulsion and Power*, 2021.
5. C. K. Westbrook, F. L. Dryer, "Simplified reaction mechanisms for the oxidation of hydrocarbon fuels in flames," *Combustion Science and Technology*, 27, 31–43, 1981.
6. H. Yamashita, M. Shimada, T. Takeno, "A numerical study on flame stability at the transition point of jet diffusion flames," *Proc. Combustion Institute*, 26, 27–34, 1996.
7. F. R. Menter, "Two-equation eddy-viscosity turbulence models for engineering applications," *AIAA Journal*, 32(8), 1598–1605, 1994.

## Acknowledgements

I thank Dr. Ambe Verma and Prof. Vinod Narayanan for their guidance, and the Department of Mechanical Engineering, IIT Gandhinagar, for the computing resources.
