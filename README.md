# Print40 R5.1 | NEMA 23 Joint 1 with AS5600 feedback

**[Download R5.1](downloads/Print40-R5.1.zip)** | [Fit kit](downloads/Print40-R5.1-fit-kit.zip) | [Build guide](Print40-R5.1/) | [STEP assembly](Print40-R5.1/assembly/Print40-R5.1.step)

R5.1 keeps the R5 40:1 reducer and adds a flexible jaw coupling, two external 6002 bearings and a 15 mm joint shaft. The AS5600 reads the shaft after the coupling. The motor input fits the 8 mm shaft specified for the Usongshine 23HS5628-8.0.

![NEMA 23 motor, two planetary stages, coupling, supported joint shaft and encoder](Print40-R5.1/cutaway.png)

**Bench prototype only.** Check the 517 mm overall length, frame clearance and stock clamp dimensions before printing. Load capacity and feedback accuracy still need physical testing. The ESP32 example has motion disabled by default. Provide independent support and a suitable brake before testing a gravity-loaded joint.

Extract the full ZIP and open **Print40-R5.1/START_HERE.html** for the workshop guide or **Print40-R5.1/Viewer.html** for the interactive assembly.

[Print quantities](Print40-R5.1/prints.csv) | [Stock hardware](Print40-R5.1/stock.csv) | [Encoder wiring and firmware](Print40-R5.1/control/) | [Validation](Print40-R5.1/CHECKS.md) | [CAD source](Print40-R5.1/source/)

---

# Print40 R5 | 40:1 NEMA 23 planetary gearbox

**[Download R5](downloads/Print40-R5.zip)** | [Calibration kit](downloads/Print40-R5-fit-kit.zip) | [Browse R5](Print40-R5/) | [Assembly STEP](Print40-R5/assembly/Print40-R5.step)

R5 supports both sun gears with pilot bearings, widens the teeth and replaces the loose planet shims with printed bearing pads. It uses 29 printed pieces and standard hardware. The housing is 120 mm in diameter and measures 244.5 mm from motor face to output face. Estimated mass is 2.75 kg without the motor.

![Print40 R5 cutaway showing the two planetary stages](Print40-R5/cutaway.png)

**Bench prototype only.** The CAD and slicer checks passed. Load capacity, endurance and positioning accuracy still need physical testing. Check the [mounting and assembly instructions](Print40-R5/BUILD.md) and [hardware availability](Print40-R5/BUY.md) before printing.

Extract the full package and open **Print40-R5/START_HERE.html** for the workshop guide or **Print40-R5/Viewer.html** for the interactive assembly.

[Print quantities](Print40-R5/prints.csv) | [Stock hardware](Print40-R5/stock.csv) | [Engineering review](Print40-R5/ENGINEERING.md) | [Validation results](Print40-R5/inspection/) | [Source](Print40-R5/source/)

---

# Print40 R4 | 40:1 printable NEMA 23 gearbox

**[Download R4](downloads/Print40-R4.zip)** | [Print the fit kit first](downloads/Print40-R4-fit-kit.zip) | [Browse the design](Print40-R4/) | [Assembly STEP](Print40-R4/assembly/Print40-R4.step)

R4 combines an 8:1 planetary stage and a 5:1 stage in a 120 mm diameter housing. It measures 206 mm from motor face to output face and weighs an estimated 2.31 kg without the motor. Every custom part is 3D printed. The metal hardware uses stock sizes.

![Print40 R4 cutaway with both planetary stages and the output flange](Print40-R4/cutaway.png)

**Bench prototype only.** R4 has passed digital geometry checks. Its load capacity and endurance remain unverified. Confirm stock parts and mounting dimensions before printing. Keep gravity loads independently supported.

Extract the full package and open **Print40-R4/Viewer.html** locally to explore the assembly. See the [build guide](Print40-R4/BUILD.md), [Egypt sourcing notes](Print40-R4/BUY.md), [print quantities](Print40-R4/prints.csv), [hardware list](Print40-R4/stock.csv) and [engineering comparison](Print40-R4/ENGINEERING.md).

---

# Print40 R3 Â· Integrated and modular builds

**[Download R3](downloads/Print40-R3.zip)** Â· [Fit kit](downloads/Print40-R3-fit-kit.zip) Â· [Assembly](Print40-R3/ASSEMBLY.md) Â· [Egypt sourcing](Print40-R3/EGYPT.md) Â· [Design checks](Print40-R3/ENGINEERING.md)

Use **[Core40](Print40-R3/Core40/)** for the integrated 40:1 prototype or **[Duo40](Print40-R3/Duo40/)** for the complete 5:1 â†’ 8:1 connection. The [5:1](Print40-R3/Unit5/) and [8:1](Print40-R3/Unit8/) units can also be built separately. All custom parts are printable. Use the matching stock hardware list. Extract R3 and open START_HERE.html locally.

| Core40 Â· integrated 40:1 | Duo40 Â· connected 40:1 |
|---|---|
| ![Core40](Print40-R3/Core40/cutaway.png) | ![Duo40](Print40-R3/Duo40/cutaway.png) |
| [CAD assembly](Print40-R3/Core40/assembly/Core40.step) Â· 270 mm face to face | [CAD assembly](Print40-R3/Duo40/assembly/Duo40.step) Â· 351 mm face to face |

**Bench prototypes only.** Estimated solid builds weigh 5.08 and 6.60 kg before the motor. No physical torque, fatigue or safety rating has been established. Keep suspended loads independently supported. The R2 and R1 files below remain separate.

---

# Print40 R2 · 3D-printable NEMA 23 gearbox

**[Download the fit kit](downloads/Print40-R2-fit-kit.zip)** · **[Download the complete R2 design](downloads/Print40-R2.zip)** · [Browse the R2 files](Print40-R2/)

This 40:1 planetary prototype uses printed custom parts and standard bearings, pins, shims and fasteners. The housing is 120 mm in diameter and measures 215 mm between mounting faces. Estimated mass is 3.01 kg before the motor, brake and external bracket.

![Cutaway of the Print40 R2 planetary gearbox](Print40-R2/preview.png)

**Print the mounting gauges first.** The output is an 84 mm flange with four M6 bolts on a 68 mm pitch circle. The design has no verified load rating. Keep the arm independently supported until the assembly has passed guarded testing and has a suitable power-off brake.

Extract the complete R2 package and open **START_HERE.html** locally for the build guide or **Print40.html** for the interactive viewer.

[STL parts](Print40-R2/print/) · [Assembly STEP](Print40-R2/assembly/Print40-R2.step) · [Hardware list](Print40-R2/shopping.csv) · [Assembly instructions](Print40-R2/ASSEMBLY.md) · [Engineering checks](Print40-R2/ENGINEERING.md)

---

The original cycloidal R1 design remains below. Its files are at the repository root. Keep the two builds separate.

# Pitch40 • R1
## Bench prototype for a fixed robotic arm base

**Start with the fit samples.** This reducer weighs about 15.05 kg before the motor, brake, frame and auxiliary fasteners. Its intended mounting is stationary. The moving arm is a separate 5 kg. A moving elbow, tip payload or heavy wrist requires a new analysis. No physical load rating has been established.

[Download the full R1 package](downloads/Pitch40-R1.zip) · [Download the fit samples](downloads/Pitch40-fit-check.zip) · [Shop and assembly guide](ASSEMBLY.md)

Extract the full package and open **START_HERE.html** locally. To use the interactive 3D viewer on its own, download **Pitch40.html** and open it in a WebGL 2 browser.

[Offline 3D viewer](Pitch40.html) · [STEP assembly](assembly/Pitch40.step) · [Parts](parts.csv) · [Other hardware](hardware.csv) · [Test log](inspection/bench_log.csv)

![The two stages and their printed discs](preview.png)

Set Explode to zero to see assembly positions. The cutaway omits selected parts. Colors identify functions. The model uses millimetres and simplified bearing envelopes.

## 01 • Geometry and build requirements

| Feature | A • motor side | B • arm side |
|---|---|---|
| Reduction | 5 lobes, 6 ring sleeves, −5:1 | 8 lobes, 9 ring sleeves, −8:1 |
| At 4 rpm output | 160 → 32 rpm | 32 → 4 rpm |
| Two different printed discs | 14 mm each | 60 mm each |
| Crank | 6 mm eccentricity, Ø35 journals | Same, opposed by 180° |
| Ring | Ø162 pitch circle, Ø22 rollers | Same diameters |
| Carrier | Six Ø14 × 8 hollow pins on Ø86 PCD | Same pattern, longer pins |
| Output sleeves | Ø18 outside, Ø14.04 bore | Same diameters |
| Finished disc bores | Ø47 seat, six Ø30.12 holes | Same diameters |
| Housing span | 56 mm | 148 mm |

Both stages reverse so the arm turns in the motor direction. The first metal carrier drives the second steel crank through a Ø20 double-D socket with 15 mm across flats. Metal bridges support both ends of the output pins. Hard-coated aluminium sleeves run on ground steel with a compatible lubricant. Check wear, breakaway torque and temperature. These plain sleeves introduce sliding losses.

**Space.** Ø214 mm plates, 302 mm from motor face to arm face, 313 mm including rear tie overhang. Add motor, brake, frame and tool clearance. The largest upright print spans roughly 199 × 199 × 148 mm. A 220 mm bed is a reasonable starting point if the usable area permits a brim. Keep the supplied orientation. Precision tubes between metal plates carry compression. The printed shrouds do not carry the clamp preload.

**Fabrication.** Four torque-carrying PA6-CF discs and two shrouds are printable. The metal folder holds nominal part models for shop review. Budget for machining, grinding and coating. If only a printer is available, stop after the fit study. Making the structural metal parts in plastic invalidates the calculations.

## 02 • Arm and drive checks

Static horizontal torque is 5 × 9.81 × 0.275 = **13.49 N·m** for the roughly uniform 550 mm arm with no payload. Measure the actual balance point. Each additional 10 mm adds 0.49 N·m. The original 14.5 N·m running assumption leaves 1.01 N·m above gravity. The ideal arm inertia is 0.504 kg·m². An acceleration of 2 rad/s² alone would use that difference before cables and drive losses.

**22 N·m is a calculation case.** The original 3–5 rpm output needs 120–200 rpm input. Assuming 60%, 70% or 80% total efficiency, 22 N·m requires 0.917, 0.786 or 0.688 N·m at the motor. Verify torque at speed with the actual motor, driver and bus. Holding torque does not establish running torque. Verify RMS and peak current conventions. Include independent torque limiting and stop on position error.

| Calculated peak ring contact pressure | 14.5 N·m | 22 N·m |
|---|---:|---:|
| A • one disc, biased gaps | 33.0 MPa | 40.7 MPa |
| B • equal sharing | 21.5 MPa | 24.4 MPa |
| B • 75% on one disc, biased gaps | 30.4 MPa | 36.9 MPa |
| B • one disc, biased gaps | 35.1 MPa | 43.2 MPa |

The original generator assumed 45 MPa allowable for PA6-CF. This is unverified for your filament, humidity, layer adhesion, heat and duty. Only about 4% nominal pressure margin remains in the last case. With contact over 70% of the width, the same force gives **51.7 MPa** by inverse square root scaling. Inspect actual contact across both discs. Correct alignment or unload the axis if contact is uneven.

The [sensitivity calculation](inspection/contact.csv) samples 361 input angles. It uses local Hertz line pressure with assumed elastic moduli of 4.5 GPa for polymer and 71 GPa for aluminium. It solves independent contact springs plus pin bending for the two interfaces separately. One gap decreases while others increase by 0, 0.04 or 0.06 mm. The assumed disc splits are sensitivity cases, not guaranteed bounds. A assumes 85% B efficiency. It includes 0.02 mm radial sleeve play. Estimated pin deflection reaches 0.11 mm, significant next to the gaps. It omits edge loading, nonlinear creep, actual position errors, full coupled equilibrium, bearing and carrier flexibility, impact, wear, fatigue and heat. The model differs from the reference generator.

**Accuracy.** The best-leverage approximation gives 0.50° or 4.8 mm at the tip on reversal. It includes sleeve play and excludes compliance, actual fits, manufacturing errors and the controller. A 1 mm target would require about 0.104° total. Measure both directions under load. Output encoder feedback helps track position but cannot eliminate physical free play.

## 03 • Print and finish

1. Print the four loose_4mm slices in trial first. These deliberately have extra clearance. Use the [A1](inspection/A_1_index.svg), [A2](inspection/A_2_index.svg), [B1](inspection/B_1_index.svg) and [B2](inspection/B_2_index.svg) templates from the arm side. Check the 100 mm scale bar at actual size.
2. Keep discs flat in the supplied orientation. Use the filament manufacturer's drying, enclosure and conditioning guidance. A hardened 0.6 mm nozzle, 0.2 mm layers, at least eight walls and solid discs are trial settings. Inspect for voids and warping. Shrouds can be lighter.
3. Choose one route per disc. Machine the finish_stock blank or use the nominal STL only if you can achieve the inspected final dimensions. Stock adds 0.25 mm normal to the tooth profile and leaves 0.25 mm radially inside the bores. Unfinished stock will bind. Add face allowance separately if required. Condition before finishing and remeasure after thermal exposure.
4. Fixture by centre and indexed hole pattern. Finish the rim and bores from a common datum using nominal STEP. The DXFs use millimetre polylines and circles for CAM checks. Do not rescale individual parts independently.
5. Target 0.070 mm radial ring gap and 0.060 mm radial output gap. STL minima were 0.0689 and 0.0595 mm. Allocate combined error including operating humidity and temperature. An initial inspection goal is under 0.03 mm total closure at either interface. Ordinary FDM can exceed this substantially. Rubbing or uncertain residual gap blocks loaded testing.

[Continue to shop requirements, assembly and test plan](ASSEMBLY.md)
