# R5.1 checks and limits

## Joint 1 calculations

For the arm handoff's 3 kg swinging benchmark the stated gravity moment is about 9.67 N·m. Using J = 0.3987 kg·m², ramping to 5 rpm in 0.5 s and adding 0.50 N·m friction gives 9.67 + 0.3987 × 1.047 + 0.50 ≈ 10.59 N·m. The handoff's 1.5 multiplier sets **15.89 N·m as a design target**. Recompute for the real mechanism including any new mass off axis. Validate the whole frame against the additional drive mass. The CAD envelope estimate totals about 4.86 kg including the motor and simplified hubs. Weigh real components before sizing the parent axis.

| Load | Motor torque at 60% overall efficiency | At 72.25% |
|---|---:|---:|
| 10.59 N·m | 0.441 N·m | 0.366 N·m |
| 15.89 N·m | 0.662 N·m | 0.550 N·m |

Efficiency is assumed. At 200 rpm motor speed, output is 5 rpm, requiring 5333.3 pulses/s at 1/8 step. The quoted 0.80 N·m motor running torque is unverified. Check actual pull-out, thermal margin and start-up drag on the selected driver and supply. The table omits rotating gearbox inertia and motor acceleration. Retain the specified 0.6–0.8 s ramp in any later motion controller and validate the motion profile. Holding torque cannot establish running torque or power-loss safety.

* Ideal solid Ø15 shaft torsional shear at 15.89 N·m is 16T/(πd³) ≈ 24 MPa. This omits stress raisers, bending, fits, fatigue and hub slip. Require rated clamps and slip tests. Nominal four-bolt Ø36 drive with only two bolts sharing gives about 441 N tangential per active bolt. Check preload loss and printed joint bearing stress under reversal.
* Each jaw has 13.5 mm radial depth, at 21.25 mean radius. At two active flanks and 21 mm face, mean pressure is roughly 1.32 MPa. One active flank doubles it. This simple average does not validate edge pressure, temperature, jaw roots or shear in TPU. Test creep, wind-up, wear and fatigue. No certified torque rating follows.
* Four driver jaws and four driven jaws occupy alternating 20° sectors on 45° centres. The nominal 24.84° insert lobes leave 0.16° at each of two interfaces, up to 0.32° ideal free reversal, about 3.07 mm at 550 mm before adding reducer and hub play. For half-angle 12.2 the same calculation gives 1.2°. Line fit gives no nominal geometric clearance. Manufacturing error or preload can dominate. The encoder can reveal these effects and cannot eliminate them mechanically.

## Evidence

* [Static](inspection/static.txt) covers the nominal assembled position. [Re-import and mesh audit](inspection/checks.txt) covers all production STEP solids, STL closure and tooth engagement over one repeating pitch at 241 positions per stage.
* [Radial checks](inspection/rotation.csv) bound swept outer radii against the stationary axial sections for the added shaft assembly and output flange, excluding intended shaft bearing fits. [Axial checks](inspection/j1.txt) give critical nominal gaps. Concentric co-rotation only. They do not simulate deformed jaws, runout or non-modelled equipment.
* [Virtual toolpaths](inspection/slicer.csv) use PrusaSlicer 2.9.8, 0.6 nozzle, 0.62 width, 0.20 layer, no supports enabled. None of the new J or E parts triggered bridge or overhang paths in this profile. [Horizontal roofs](inspection/roofs.csv) remain on some base parts. Check the fine-layer schedule separately. No printer, material or strength validation.
* [Controller log](inspection/controller.txt) is a host simulation. No physical build, electronics, loading, brake or robot clearance test has been performed. All stock dimensions are acceptance criteria until measured. Local supply remains unconfirmed.

## Reproduce

From this directory use Python 3.10 in an isolated environment with source/requirements.txt. Run the following commands in order. The STEP build uses OpenCascade. _mesh is a generated viewer cache, not a printing directory.

    python source/build.py --mesh
    python source/build.py --step
    python source/kit.py
    python source/check.py
    python source/rotation.py
    python source/support.py
    python source/viewer.py
    python control/test_j1.py
    python source/slice_audit.py PATH_TO_PRUSA_SLICER_CONSOLE

The slicer audit script targets Windows. Edit the actual purchased interface in source/joint.py before rebuilding. Its default hub pattern is an envelope. Changing a dimension requires revisiting dependent clearances, shaft lengths, screw engagement, fixture, printed gauges, wiring and the manual. The base folder contains historical R5 checks only. Reuse the same gear set. Other legacy scripts are for the original reducer and are outside this validation sequence.
