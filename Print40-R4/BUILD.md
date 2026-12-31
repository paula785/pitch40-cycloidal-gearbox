# Print and assembly guide

Dimensions in mm. Look from the arm toward the motor. Positive Z points out toward you, with Z0 on the motor face. Angles increase anticlockwise from the right. Read [procurement](BUY.md) before printing. Treat all specified fits as CAD targets.

## 1. Qualify the process

- Use a hardened 0.6 mm nozzle with a feed path and hot end rated for the material. Follow the material sheet and printer limits. The [PA612-CF15 sheet](https://fiberon.polymaker.com/wp-content/uploads/TDS_FIBERON-PA612-CF15_V1.1_EN.pdf) specifies 250–300 °C nozzle, 40–50 °C bed and fan off. Dry as specified at 100 °C for 10 h with suitable equipment, print from a dry box and use ventilation. If reproducing the annealed data use a controlled 100 °C for 16 h and measure after cooling and conditioning. Never anneal an assembled gearbox.
- Begin trials at 0.20 mm layers, about 0.62 mm line width, six perimeters or solid for thin regions, full density and slow outer walls. Check every tooth path and bearing seat in the slicer. Tune flow and XY hole compensation using the same stock, orientation, conditioning and thermal history as final parts. Avoid scaling an entire gear to fix a hole. Print with axes vertical as supplied. Keep seams off working flanks and race seats. Check bridges at nut traps and blind sockets. Use local removable supports if required. Reject distorted seats, open roots or failed bridges. Reprint for fit.
- Print fit/01, 02 and 10 against real interfaces. Fit/03 checks the stock flange. Fit/04 through 07, 11 and 12 check pins, bearings and journals. Fit/13 and 14 check nut pockets and buttons. Each seat must hold the correct race without distorting it, rubbing a shield or letting a race creep. Gauges do not guarantee roundness on the long prints.
- Try the 08 pilot and 09 sockets. Choose the smallest width clearance that seats by hand without rocking or cracking. Standard is 0.08, alternatives 0.04 or 0.16 mm total. Change only the flange. Check actual full-depth seating independently. The pilot is Ø25.2 into Ø25.36.
- For each stage print the fixed jig, one 3 mm ring and sun and a set of 3 or 4 matching planet slices. Align per the [A](inspection/A_clocking.svg) or [B](inspection/B_clocking.svg) template. Hold the jig, let the ring turn freely in the rim and rotate the sun slowly in both directions. This stationary-carrier test has a different ratio from the gearbox. Use it only for detecting local binding. Try the 0.19 planet set if tight, 0.10 only if the standard 0.13 is loose. Filenames refer to total theoretical backlash of one mesh. Change the whole set in that stage. Do not mix sizes. Retest at operating humidity.
- Follow prints.csv for production quantities. Measure conditioned parts, especially long B faces. Verify the 0.6 thrust shims are flat and 5 mm spacer pair heights agree. Do a dry bearing stack first. Axial play, dimensional variation or bearing drag calls for adjustment of the printed parts. Never pull an ill-fitting stack together with the screws.

## 2. Assemble the cages

1. Install two 608 bearings per planet, flush in the opposite faces. Apply seating force only to the fitted race. The 8 mm shafts are captive, with 5 mm engagement per end in 5.25 mm pockets. Confirm they never bottom out or slip off the end of a full land.
2. Seat M4 nuts on the back of each bridge. Put pins into the blind holes, then one thrust shim, planet, and second shim per pin. Use Ø8 × 30 for A and Ø8 × 60 for B. There is only 0.2 nominal axial freedom per planet. Ensure the shims touch only the inner races.
3. Before fitting B_carrier, retain its four rear M5 nuts temporarily in the deep sockets. They receive the flange screws later. Keep any temporary retention material clear of faces and gears. Close with the matching carrier. Fit three M4 × 30 screws from the A front or four M4 × 60 from the B front into the bridge posts. Seat evenly, verify all heads below the plate and every planet free. No steel-bolt torque table applies to these printed seats.
4. Use the clocking sheets to mark the gear teeth. At home the rightmost planet has a space facing a sun tooth. A planet centres lie at 0°, 120° and 240°, B at 0°, 90°, 180° and 270°. Recheck timing while inserting each cage. Never force a misphased planet.

## 3. Close from the motor forward

Each of seven stationary seams gets four printed Ø5 × 6 buttons in its matching recesses. There are two Ø109 tie patterns offset 22.5°. At each step test for free rotation. Check screw engagement and head recesses with real hardware. Place each captive nut on its flat seat before covering it.

| Z interval | Assembly |
|---|---|
| 0–7 | Mount M_mount on the NEMA 23 using four M5 nuts, with screw tips flush or recessed. Verify 47.14 square and pilot. Rear tie heads remain outside motor body |
| 5–26.5 | Attach A_sun to the hub with four M3 × 10 heads from behind, nuts toward teeth. Fit hub on shaft, boss rear at Z5 and flange face Z18. Align one grub screw with the flat. Check pilot concentricity, actual shaft tip short of Z23 and free clearance. Fit M_shroud from Z7 |
| 26.5–62 | Install A_ring, cage and sun in mesh. Bridge rear is Z27 and A_carrier starts at Z54. Check free motion |
| 62–73.5 | Seat the 61907 from the front of A_cup. Guide over the second sun, support the appropriate races and check the rear shoulder |
| 73.5–82 | Slip A_keeper_shim onto the journal against the inner race, install DIN 471 clip into the printed groove. Inspect full engagement, free rotation and groove integrity. Fit A_divider with eight B nuts behind and eight A nuts in front. Close A with eight M5 × 80 from the motor side |
| 82–148.5 | Fit B_ring on the offset pattern and engage the B cage around the integral sun. B bridge rear Z82.5, carrier starts Z139. Keep the four flange nuts in place |
| 148.5–169 | Fit B_cup with first 61810 at Z150, inner and outer printed spacers at Z157, second 61810 at Z162. Confirm no unwanted preload or seal contact |
| 169–179.5 | Capture eight M5 frame nuts behind B_lid. Fit lid with eight M5 × 100 from the front to the divider. Heads finish 0.5 below the front face. Verify axial freedom |
| 169–206 | Place N_sleeve against the front inner race. Fit the frame bracket before the rotating flange if needed. Capture the four M6 nuts behind N_flange. Engage pilot and all four dogs. Fit four M5 × 60 from the front to the carrier. Tighten incrementally and check drag, flange runout and end play |

Frame screws on Ø95 must enter about 10.2 mm beyond the stationary face, with tips clear of the cup. Arm screws on Ø68 must project about 11.5 mm into the flange. Verify full thread engagement and clearances on the real stack. Choose a standard length and external washers to suit actual bracket thickness. The motor face, frame and rotating flange are three distinct interfaces. Keep the bracket, tools and bolt heads outside the swept Ø84 flange. A 10 mm nominal axial gap needs allowance for movement. The bracket and robot structure are outside this design.

## 4. Qualification gates

Use [bench.csv](bench.csv) for records. Keep the arm removed during development. Provide guarding, independent support, a positively restrained torque fixture, remote stop and power-loss restraint. Isolate power and stored energy before inspection. Never rely on a stepper, gearing or this printed clip to hold a suspended arm. A gravity-loaded joint needs an independently sized fail-safe holding system and mechanical fall protection. [Robot brake examples](https://www.mayr.com/en/lp/robotics-and-automation).

1. With the drive isolated, rotate 40 input turns in both directions. Expect one forward output revolution per 40. Record high spots and backlash. Mark the shaft, hub, screws, pins and races for creep detection.
2. Start guarded and unloaded at low speed. Record input and output motion independently. Increase speed only after confirming no binding. Measure temperature and current, then measure actual input and output torque at speed. Compute efficiency from the ratio of output to input mechanical power.
3. With a rated dynamometer and independent support, start at low resisting torque. Review after each increment. Establish limits for temperature, play and load from the application and measured coupons before increasing load. Check contact marking on multiple planets and broad face coverage in both directions. Investigate any edge loading, eccentricity or shaft deflection.
4. Only after independent review of earlier results consider the running case. Recheck hot, after cooling and after representative reversals. Quantify creep under restrained hold and inspect tooth roots, printed lugs, clip groove, pin sockets and bearing seats. Stop for increasing lash, heat, debris, skipping, loosening, rubbing or cracking. The 22 N·m scenario needs separate engineering review and protection before any proof trial.
5. No arm installation until actual joint loads, bearing moments, support, brake and power-loss behaviour are independently verified. An elbow installation requires a separate mass and inertia model.
