# Print40 R5.1  /  Joint 1 upper pitch
**NEMA 23 → 8:1 → 5:1 → flexible jaw pair → independently supported Ø15 shaft → AS5600**

Bench prototype for the Usongshine 23HS5628-8.0 in the arm handoff. No J2 parts. Use the [interactive assembly](Viewer.html) to isolate the J1 support or AS5600 section. The displayed count is ideal simulated motion.

![Assembly](cutaway.png)

**Start with measurement and fit samples.** The motor rear to the four outer screw tips takes **517 mm** on axis. Reserve additional space for leads, guards, fastener access, arm movement and an independent holding device. The gearbox remains Ø120. The new anchor is 132 square. This full layout may be too wide for the existing robot. No arm or frame CAD was available. Check the 1:1 envelope before buying a shaft or printing gears.

| Where | What to use |
|---|---|
| [assembly](assembly/Print40-R5.1.step) | Nominal solid assembly including simplified motor and purchase envelopes |
| [print](print/) · [quantities](prints.csv) · [individual STEP](step/) | 36 different printed parts, 49 pieces with repeats. About 2.21 kg solid polymer before waste |
| [R5 motor and gear samples](base/fit/) · [J1 samples](fit/) | Test these first. The alternative spiders replace the default one |
| [stock](stock.csv) · [BOM](BOM.csv) · [positions](placement.csv) | Stock list consolidates modelled items. BOM counts the motor shaft and sensor package separately for CAD only |
| [Base assembly](base/BUILD.md) · [procurement](base/BUY.md) | Existing reducer, unchanged. Its own inspection data and mass stop at the R5 flange |
| [Encoder and controller](control/README.md) · [bench record](bench.csv) | Wiring, calibration, tests and limited correction |
| [Verification](CHECKS.md) | Assumptions, load screening and repeatable CAD checks |

## 1 · Measure before printing

* Motor target is 57.2 square × 56 long, Ø38.1 pilot and four M5 clearance positions on a **47.14 mm square**. The model assumes a 1.6 high pilot, round envelope of an **8.0 mm D shaft projecting 21** from the face, 0.5 clearance to the sun. Measure the real shaft, flat, flange thickness, hole diameters, pilot and mounting screw access. A 6.35 shaft or a longer shaft requires a different interface. Motor flange bolts are additional. Choose stock length for full nut engagement without entering the hub or shroud. Use the R5 metal hub and check set screw retention on the flat. This hub uses set screws. If a split clamp is required, qualify a matching stock clamp before use.
* Check 01_motor, 03_hub and 15 jig in base/fit. Verify physical screw passage through the stock motor hub. See [M3 alternative](base/BUY.md) for the input only. Keep the output M5 pattern unchanged.
* Use a finished, straight Ø15 × 150 shaft compatible with both 6002 inner rings and keyless hubs. The two metal **drive and arm clamps are provisional purchase envelopes**. Each needs Ø15 bore, ≤48 OD, nominal width 20, four tapped M5 on Ø36, sufficient thread depth and radial tightening access. Test hub_pattern. Require supplier ratings for reversible torque, axial retention and speed, then prove the fit and slip resistance. A stop collar has no assumed drive rating. No exact local match has been verified. If unavailable, change the printed interface to suit a rated stock hub and repeat the checks. No machining of any stock part is intended.
* Supply a separate rigid fixed frame with a rear reducer support and two independent bearing cheeks. J_anchor uses four Ø6.7 on 110 square. J_locating and J_float each use four Ø6.7 on 78 × 50. Keep frame members clear of the arm swing and jaw pair. The thin anchor alone must never cantilever this motor and reducer. Supply frame fasteners, arm adapter and bolts, a guard, independent mechanical restraint and brake, wiring, strain relief, suitable adhesive and driver interface separately. Check the combined mass on any upstream structure.
* The E_board template is a 23 square × 1.6 PCB with the chip centred and protruding 1.5 towards the magnet. Compare your PCB including passives, solder pads, connector and cable exit to E_tray. Require clear landing areas on the tray and passives clear of the Ø17.2 window and rotating cup. A different breakout may need a revised tray. [Egyptian module listing](https://store.fut-electronics.com/products/magnetic-encoder-rotary-position-sensor-as5600) is a sourcing lead only. Check magnet type separately.

## 2 · Fit and assemble

All dimensions in mm. Z0 is the motor face, increasing toward the encoder. Print rigid parts in dry, conditioned PA612-CF15 with a hardened 0.6 nozzle. Use the [base print guidance](base/BUILD.md). For the E rotor and driven jaw use the exported STL orientation. Use 0.10 layers where 0.20 cannot resolve a height, notably the 13.5 driver base and 21.5 jaws. Print J_spider and TPU samples in compatible 95A TPU, solid, with a separate flexible filament profile. Measure after conditioning. Reject loose fits, distorted teeth, brittle jaws, unexpected drag or axial preload.

1. Assemble the unchanged R5 using base/BUILD.md. At Z218 fit J_anchor with eight M5 × 20 from the front, before the output flange. Check 14 mm projection, screw heads, rear gear clearance and flange movement. Mount N_flange with four captive M6 nuts and its own four M5 × 70 screws. Attach J_driver with four M6 × 25 through 13.5 into those nuts. Check 11.5 projection. Secure the rear support.
2. Try the two shallow jaw samples around a 3 mm TPU slice with the sample bases 3.8 apart. Index the two jaw sets 45° apart. Try 12.42 first, 12.20 if tight or 12.50 for a nominal line fit. These labels are tooth half-angles. Never force a fit. Recheck the selected full-height spider for free axial accommodation, torsional play and drag. The 12.42 full insert is print/J_spider.stl.
3. Fasten J_driven_plate through the recessed face to the drive clamp with four M5 × 20, before fitting the spider. Check the screw heads sit below the jaw floor and 10.5 of thread fits. Clamp the hub at Z295–315 with shaft end flush. Install J_inner_long from Z315 to 326. Fit a 6002 into J_locating, shoulder to the motor. Seat from the open side and close with J_cover using four M4 × 25 from the rear and four M4 nuts. Measure actual outer race retention. The nominal seat is Ø32.08 × 9. Use fit/seat samples to adjust for actual printing errors.
4. Slide the locating unit onto the free shaft end. Fit the arm hub at Z347–367 with attachment face toward +Z. Install the arm interface before the second block if necessary. Allow clearance for the near tie tips at Z346 and far tie heads at Z392. The arm fasteners, actual link and its swept volume require separate verification. Keep the link off during bench work.
5. Fit the second 6002 in J_float at Z396–410. Its seat is 9.4 deep to provide 0.4 nominal outer ring float. Fit J_cover, four M4 × 65 from the rear, the short inner spacer and stock stop collar at Z416–428. Retain the covers temporarily while building. Both spacers must touch inner rings only. Check seals and actual inner ring shoulder widths. Set collar position for free motion without thrust preload. Check end float by indicator. Align both cheeks independently and support the arm load through them.
6. Bring the two supported assemblies together with the TPU insert between them. The jaw bases face each other at Z258 and 280, tips 0.5 clear of the opposite face and insert 21 thick. Check parallelism, runout and clearance through one full revolution by hand. Do not use the spider to pull misaligned shafts together. Guard the rotating parts.
7. Install the encoder per [control](control/README.md). The four distal screws also retain the outer bearing cover. Use secure temporary retention when servicing the sensor. Never loosen that cover with a load on the joint.

![Encoder detail](mode6.png)

## Release limits

This model has no installed brake, protective stop, redundant sensing or tested load capacity. Isolate power, block gravity motion mechanically and guard the mechanism. Run unloaded in a restrained fixture first. Keep people out of the sweep and pinch zones. Require a qualified design review and safely contained load and power-loss tests before attaching a gravity-loaded arm. Follow [OSHA robot safeguarding guidance](https://www.osha.gov/otm/section-4-safety-hazards/chapter-4).
