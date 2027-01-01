# Print40 R5 engineering review

**Build decision.** Use the calibration parts first. This design targets a guarded test stand. Moving it to the elbow would require a new shoulder torque budget. Its estimated 2.75 kg excludes the motor, joint support, brake and external bracket. If that mass is additional and moves 275 mm from the shoulder axis, it adds roughly 7.41 N·m when horizontal.

## Design tradeoffs

| Metric | [R4](https://github.com/paula785/pitch40-cycloidal-gearbox/tree/ac519b99e58c994bdf7e287c5d3e9fdfe17008a0/Print40-R4) | R5 |
|---|---:|---:|
| Housing OD · motor face to output | 120 × 206 mm | 120 × 244.5 mm |
| Overall length including rear heads | 209.6 mm | 249.5 mm |
| Estimated mass, same filament | 2.31 kg | 2.75 kg |
| Printed pieces / distinct files | 67 / 25 | 29 / 23 |
| Loose planet shims / locating buttons | 14 / 28 | 0 / 0 |
| Standard tip width before rounding, minimum | 0.832 mm | 1.249 mm |
| Downward-facing roofs above the bed | 16 files | 9 files |
| Bearings | 17 | 19 |
| Nominal external contact ratio A / B | 1.286 / 1.256 | 1.098 / 1.146 |
| Mesh plus free drive movement at 550 mm, standard | 4.79 mm | 4.31 mm |

[Moaaz V2.1](https://github.com/moaaz9222/nema23-40to1-cycloidal-gearbox/tree/898847565f2434a434f61b9c6e5493427242e429) lists 260 mm and about 3.35 kg. Its purchased-first-stage hybrid is shorter than R5. No physical performance comparison is available. R5 prioritizes print features, pilot support and face width over R4 compactness. The two 205 mm keys require a sufficiently long bed. The additional pilot bearings also increase sensitivity to eccentricity.

## Tooth geometry and reversal

- A has a 9-tooth sun, three 27-tooth planets and a 63-tooth fixed ring, module 1.51, pressure angle 22.5°, 28 mm face. B has a 12-tooth sun, four 18-tooth planets and a 48-tooth ring, module 2, pressure angle 25°, 58 mm face. Each planet runs on two 608s. Ratios follow 1 + ring/sun. One positive output turn takes 40 positive input turns.
- A uses a deliberate transfer of pitch tooth thickness to the sun, corresponding planet thinning and matching internal space correction. The sun tip and planet tip radii differ from a full-depth rack. These profiles are directly printed. Do not substitute generic hob profiles or mix earlier gears. A has little contact-ratio margin over one. Any tip loss from slicing, roughness or wear matters.
- [Static check](inspection/static.txt) uses nominal solids at home. [Swept clearance](inspection/envelopes.txt) bounds relative motion of extruded sections using centre distances and radial envelopes and treats posts separately. [STL checks](inspection/checks.txt) include all home planet positions and 241 angular positions over a repeating engagement per stage. The nominal centred flank gap is at least 0.057 mm for standard gears. Gaps close under torque.
- [First contact](inspection/takeup.csv) uses angular bisection at 121 positions per mesh and both directions on the sampled analytical profiles. Nominal pitch motion to touch is about 0.062–0.072 mm per side. This test adds a check for local gaps at tooth handoff. It does not calculate contact forces, elastic transmission error or loaded efficiency.
- Estimated mesh reversal at 550 mm is 550 × j × [1/(27.18 × 5) + 1/30]. The free-drive contribution if clamp friction is overcome is approximately 550 × total slot clearance / 23.5. The standard 0.13 mm mesh and 0.06 mm slots give 2.91 + 1.40 = 4.31 mm. The 0.09 and 0.04 combination gives about 2.95 mm, only if fit trials permit it. Neither number includes hub movement, pilot translation, bearing play, wear, load deflection or motor error.
- At 22 N·m, assuming two of four output dogs carry torque at 18 mm mean radius, nominal average contact pressure is about 9.4 MPa across a 10 × 6.5 mm area. Actual edge stress may be far higher. Check witness marks on the hub, bolts and flange. The clamp screws have limited nominal thread overrun. Refer to [stack measurements](inspection/stack.txt) and measure actual threaded engagement including chamfers.

## Supported sun calculation

Each sun ends in a 7.94 mm printed journal inside an 8 mm bearing. Its outer race seats in a 22.07 bore split between the thrust plate and carrier. A 0.1 mm nominal axial shoulder gap avoids deliberate preload. The inner shoulder can transfer axial thrust toward the motor. Verify actual motor thrust limits, pilot end play and coaxiality. The printed circlip groove is eliminated. The separate output support must carry external thrust and bending until a specific joint is qualified.

[Support calculation](../source/support.py) integrates an Euler–Bernoulli beam with variable section from horizontal STL polygons. It fixes the gear base, uses the gear, shoulder and journal sections and treats the tip bearing as a radial support with specified initial freedom. A and B resultant forces act 23 and 38.2 mm from the gear base. Pilot centres are 41.6 and 71.8 mm away. A net load comes from the vector sum of planet forces. At equal opposed loads it cancels, but torsion and tooth loading remain. The 0.065 mm nominal radial travel combines the two CAD radial clearances. Bearing internal play, creep, plate flexure, misalignment and local layer failure are omitted.

| One active planet, dry Z modulus, movement at load centre | Without pilot on same R5 section | With pilot and 0.065 mm initial travel |
|---|---:|---:|
| A, 14.5 N·m | 0.067 mm | 0.036 mm |
| A, 22 N·m | 0.102 mm | 0.042 mm |
| B, 14.5 N·m | 0.129 mm | 0.048 mm |
| B, 22 N·m | 0.196 mm | 0.062 mm |

See [pilot sensitivity](inspection/sun_support.csv) for 0, 0.065 and 0.15 mm freedom and wet versus dry stiffness. With two equally loaded adjacent B planets at 14.5 N·m the estimate is 0.041 mm. The simple support is rigid after it makes contact. This is optimistic about actual bearing support stiffness. A tight, skewed pilot may instead increase drag. Stop for any noticeable periodic binding.

## Contact, bending and fatigue

[Load cases](inspection/loads.csv) use the sun input torque divided by pitch radius and active planets. For the normal force divide the resulting tangential force by cosine of pressure angle. Pitch pressure is the square root of force × equivalent modulus divided by π × effective width × reduced curvature radius. Equivalent modulus for matching polymers is E / [2(1−ν²)] with ν assumed 0.38. The [filament data sheet](https://fiberon.polymaker.com/wp-content/uploads/TDS_FIBERON-PA612-CF15_V1.1_EN.pdf) supplies XY and Z coupon moduli. It supplies no gear endurance or allowable Hertz stress.

| Dry XY screen at 70% effective width | A | B |
|---|---:|---:|
| 14.5 N·m, two active | 31.61 MPa | 34.83 MPa |
| 22 N·m, two active | 38.93 MPa | 42.90 MPa |
| 22 N·m, one active | 55.06 MPa | 60.67 MPa |

R4 gave 48.73 and 46.87 MPa in the two-planet 22 N·m case. The historical 45 MPa line is a comparison assumption only. A single loaded planet remains concerning. So do fibre abrasion, printed-seat relaxation, layer strength, fatigue and local tooth error. The simple tooth cantilever check uses one loaded tip, a root chord and full height. It omits stress concentration, simultaneous pairs, cyclic reversal and the internal ring root.

The central point-load case in loads.csv is deliberately conservative for pin bending. [Axle calculations](inspection/axles.csv) also put equal reactions at the two bearing centres, 7 mm from the effective end supports. B at 22 N·m with two planets gives 154 MPa and 0.068 mm for the central load or 33 MPa and 0.022 mm for the split reactions. The latter assumes equal bearing reactions and pinned supports in rigid plates. Neither covers a loosened plastic seat. Specify actual pin material and measure bearing marks.

## Arm and drive

For a uniform 5 kg, 550 mm arm with no payload, horizontal gravity torque is 5 × 9.81 × 0.275 = 13.49 N·m. The 14.5 N·m scenario leaves only 1.01 N·m above that. A uniform rod has about 0.504 kg·m² inertia, so 2 rad/s² already uses that difference. R5 has no established rated torque.

At 3–5 rpm the motor needs 120–200 rpm. Using an assumed 85% per stage, 14.5 and 22 N·m require 0.502 and 0.761 N·m before acceleration, or 0.627 and 0.952 with a 25% allowance. At 60% overall the latter becomes 1.146. The allowance is arbitrary. [Motor sensitivity](inspection/motor.csv) and [speed–torque guidance](https://www.orientalmotor.com/stepper-motors/technology/speed-torque-curves-for-stepping-motors.html) explain why a 1.26 N·m holding figure is insufficient. Verify the real motor and DM542 at 24 V and intended current. Do not infer torque from the NEMA frame size.


## Print verification

I sliced each of the 23 standard STLs independently using [PrusaSlicer 2.9.8](https://github.com/prusa3d/PrusaSlicer/releases/tag/version_2.9.8), Arachne widths, a 0.6 mm nozzle, 0.62 nominal extrusion width, 100% infill and no support generator. See [standard slices](inspection/slicer.csv) and [fine slices](inspection/fine.csv). The CSV path counts represent extrusion moves by role. A setting of zero support is a test condition. It does not demonstrate that real overhangs are printable.

All six gear profiles had external perimeter samples near all expected tips in the selected layer of each part. The test assigns external path vertices to each tooth sector, corrects for the STL bounding box and assumes half the nominal bead width. A sample is counted within a 0.20 mm radial shortfall. The estimate cannot distinguish actual bead width, two perimeter tracks, filled roots, backlash, cooling or dimensional errors. The 1.249 mm minimum applies to nominal standard tips before rounding. A loose A planet is thinner at about 1.196 mm. Inspect the exact sliced variant.

The 0.20 mm trial rounded a few nominal heights by 0.10 mm. Use the second schedule of 0.20 mm first layer and 0.10 mm thereafter for A_sun, A_carrier, A_divider, B_carrier and N_flange if the printer and material can reproduce it. The second pass restored nominal total heights for these parts. Measure critical features again after printing. Across the supplied orientations, nine distinct parts have horizontal downward faces. Check the [roof audit](inspection/roofs.csv), especially under the nut seats, bearing retention lips and key pockets. The new flat A_sun has no such roof. A physical print and wear test are still required.

