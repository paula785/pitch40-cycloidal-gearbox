# Print40 R2
## 40:1 planetary gearbox for a NEMA 23 motor

**Start with the small fit set.** This is an untested prototype for a 5 kg, 550 mm, roughly uniform arm without a payload. All custom parts are for FDM printing. No custom turning, milling, shaft broaching or CNC gear cutting is specified. Use stock bearings, smooth steel pins, shims and fasteners. Do not use printed hardware substitutes.

[Run the offline 3D viewer](Print40.html) · [STEP assembly](assembly/Print40-R2.step) · [Print list](print_list.csv) · [Hardware](shopping.csv) · [Assembly](ASSEMBLY.md) · [Calculations](ENGINEERING.md)

![Section through the three printed planetary stages](preview.png)

**Do not hang the arm on the first print.** The load calculations are estimates. A real joint needs a rigid support, independent fall protection, a suitable power-off brake and guarded qualifying tests. The gearbox can back-drive.

### How it fits

| Feature | Revision 2 |
|---|---|
| Envelope | Ø120 mm housing, 215 mm motor face to arm face, 229 mm including the rear stud overhang. Add motor, bracket, guards and brake |
| Calculated mass | About 3.01 kg with solid prints, including about 2.04 kg of polymer. Motor and external hardware excluded |
| Print bed | Largest footprint 120 × 120 mm. Tallest part 72.4 mm. Leave brim clearance |
| Input | 47.14 mm square M5 pattern, Ø38.3 × 2 mm recess, nominal Ø8 D shaft with 0.5 mm flat. Assumes 21 mm projection with at least the outer 16 mm flat |
| Fixed front mounting | Four M5 on 47.14 mm square. Flat face without a pilot. Allow clearance for a rotating Ø37.7 sleeve and external studs on Ø110 |
| Arm attachment | Ø84 rotating flange with four captured M6 nuts on a Ø68 circle. Four holes on a 48.08 mm square. The arm needs a matching face |
| Output speed | 3–5 rpm from 120–200 rpm motor input, same direction |
| Construction | 24 unique production STLs, 34 printed pieces in total, 30 ball bearings, 176 bought pieces including washers and nuts |

The original motor's bolt pattern is retained. The rotating flange replaces the former Ø8 output shaft. If your arm has an 8 mm clamp, this is **not a direct replacement**. Check both gauges before printing the housing. There is only 4 mm between the stationary front plate and the back of the rotating flange. A bracket in that gap needs flush fasteners, an adequate centre opening and positive clearance throughout rotation. Aim for at least 1 mm axial running clearance after accounting for runout. If the bracket cannot fit, support the case with a separate cradle at both ends. Do not cantilever the entire reducer from a thin motor bracket.

### First prints

1. Print [01_mount_120](fit/01_mount_120.stl) and [02_arm_84](fit/02_arm_84.stl) flat at 100%. Check both faces on your robot. The first gauge represents the stationary front opening. The rear motor pilot recess is a different diameter.
2. Try [03_input_D](fit/03_input_D.stl) on the actual motor. It should slide without cracking or obvious rocking. Check the flat length before printing the sun. The gauge tests the D section only.
3. Print [04_pockets](fit/04_pockets.stl) with the clipped corner at top left. From left to right it checks Ø22.03 and Ø16.03 bearing pockets, then Ø8.08, Ø5.08 and Ø4.14 pin holes. Also try the three journal and seat rings with real 6811, 6808 and 6807 bearings. Condition nylon before final checks.
4. Test a 3 mm sun, planets and ring for each stage. Use the actual planet counts below. Arrange on the matching 1:1 clocking sheet viewed from the arm side. The sheet shows tooth phase. These slices cannot carry the arm.
5. Change slicer hole compensation or contour compensation in small measured increments and repeat the relevant gauge. Keep all tooth pitch diameters, pin centres and bolt circles unchanged. Avoid scaling the complete model. If a small gap cannot be reproduced, pause before spending material on the full set.

### Gears and printing

| Stage | Sun / planet / ring teeth | Planet copies | Module | Width of planet | Reduction | Clocking |
|---|---|---:|---:|---:|---:|---|
| A | 36 / 24 / 84 | 4 | 1.15 | 13.8 mm | 10/3 | [A](inspection/A_clocking.svg) |
| B | 36 / 18 / 72 | 4 | 1.35 | 18.8 mm | 3 | [B](inspection/B_clocking.svg) |
| C | 20 / 20 / 60 | 5 | 1.60 | 43.8 mm | 4 | [C](inspection/C_clocking.svg) |

Print one of each STL in **print** except the planets, which require 4, 4 and 5 copies. A carrier includes B's sun and B carrier includes C's sun. The printed ring teeth double as the structural housing. Each planet rides on two ball bearings and a steel pin supported by two carrier plates.

- Start with the **default planets**. Try the loose slices in **options/loose** only after checking pitch, bearing alignment and elephant foot. The tight slices in **options/tight** are for a calibrated printer. Use one fit throughout a given stage. Replace only the planets. Files ending in slice are test pieces. No hand reshaping of the teeth is intended.
- The estimate assumes dry, conditioned PA6-CF and solid parts. Use your filament maker's nozzle size, enclosure and drying guidance. A hardened 0.4 mm nozzle if the filament supports it, 0.16–0.20 mm layers, at least six perimeters and solid load paths are trial settings. Check slicer preview for disappearing tooth tips. Do not assume a 0.6 mm nozzle reproduces the smallest tips.
- Keep the supplied STL orientation. The input sun is already flipped for printing. Journals and cage posts point up. Use elephant-foot compensation, tune bridging at sockets and nut traps and keep supports off gear flanks. Verify no delamination, undersized sockets or warped faces. Print test parts in cheaper plastic only for fit checks.
- The CAD journal diameters are 0.03 mm below nominal and bearing seat diameters 0.03 mm above. These are calibration starting points. Rings must seat square without spinning or squeezing the races. Use test prints to select a snug result and check after humidity and temperature conditioning. If that cannot be achieved by printing, do not proceed to load testing.

