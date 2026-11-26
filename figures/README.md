# Figures

Contours and plots from ANSYS Fluent, plus the comparison plots against experiment and theory, sorted by case.

| Folder | Case | Contents |
|---|---|---|
| `1_setup_and_mesh/` | Geometry and mesh | Domain geometry, mesh inflation settings, mesh quality (min. orthogonal quality 0.644) |
| `2_air_only/` | Air only (solver check) | Density, Mach, wall pressure (Fluent), wall pressure vs oblique-shock theory and vs experiment |
| `3_h2_nonreacting/` | H₂ non-reacting (validation) | Density, Mach, H₂ mass fraction, wall pressure (Fluent), wall pressure vs experiment |
| `4_h2_reacting/` | H₂ reacting (validation) | 2000 K hot patch, temperature, Mach, H₂O mass fraction, wall pressure (Fluent and vs air-only), velocity and temperature vs experiment (LDV / CARS) |
| `5_c2h4_nonreacting/` | C₂H₄ non-reacting | Residuals, density, Mach, C₂H₄ mass fraction, stoichiometric line, wall pressure (Fluent and vs theory) |
| `6_c2h4_runs_A_to_D/` | C₂H₄ reacting, Runs A–D | Run A Mach and temperature (T₀ 612 K), Run B brief ignition and wall pressure, Run C temperature, Run D H₂-pilot flame |
| `7_c2h4_runE/` | C₂H₄ reacting, Run E (20 % H₂ pilot) | Temperature, Mach, static pressure, CO, CO₂, H₂O, C₂H₄, H₂, wall pressure (non-reacting vs Run B vs Run E), centreline T and u, heat of reaction, Takeno flame index |
| `8_performance/` | Performance analysis | Mixing efficiency (non-reacting) and total-pressure loss along the combustor |
| `readme/` | – | Images shown in the main README |

Experimental data in the comparison plots are digitised from Oevermann (2000) / Waidmann et al. (1995).
