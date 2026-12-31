# R3 engineering limits and qualification

## What the digital checks establish

All four models use straight involute gears, 25° pressure angle, reduced addendum 0.88 module and nominal dedendum 1.16 module. Each fixed ring gives the carrier a reduction of 1 + ring teeth / sun teeth. Each mesh uses 0.18 mm total transverse backlash. Phase marks and planet count follow the evenly spaced assembly condition. In each model, see inspection/checks.txt, static.txt, motion.txt and loads.csv. Coordinates are in millimetres, angles in radians and rotation rates in turns per input turn. Modelled steel fasteners omit threads and driver sockets. Bearings are solid annular envelopes. The motor hub includes the clearance holes but omits grub screw detail. Commercial hardware still requires dimensional checks.

| Stage | Sun / planet / ring | Planets | Module | Pitch radius to axle | Face width |
|---|---|---:|---:|---:|---:|
| 5:1 | 20 / 30 / 80 | 4 | 1.56 | 39 | 27.6 |
| 8:1, Core40 first | 12 / 36 / 84 | 3 | 1.50 | 36 | 17.6 |
| 8:1, Duo40 second and Unit8 | 12 / 36 / 84 | 3 | 1.50 | 36 | 37.6 |

- The STEP check reopens each CAD part and assembly and checks solid validity. The STL check tests volume, connected bodies, print datum and nominal gear sections. It checks all home planet positions and samples a repeating engagement at 241 positions per stage. Nominal minimum flank gaps are about 0.079 mm. Thermal growth, layer seams and XY errors can consume this clearance.
- The home collision check tests overlapping bounding boxes by solid intersections on faceted geometry, using a threshold of 0.0001 mm³. The motion screen checks velocity relationships and repeating mesh sections. These tests do not simulate every contact under load. Printed distortion, preload, vibration and access for actual tools need bench inspection.
- For Duo40 the conversion check also compares common production STLs byte for byte, verifies the four rotating bolt axes, eight stationary axes and mating planes, and checks that the 5:1 carrier and 8:1 sun have the same angular speed. The 8:1 housing must stay fixed. Expect one forward output turn for 40 forward motor turns.
- Reversal at 550 mm due to mesh backlash alone is estimated as 550 × the sum of each mesh backlash divided by carrier radius and downstream reduction. Core40 gives 3.09 mm and Duo40 3.07 mm. These values exclude input slip, hex clearance, screw compliance and bearing movement. A 0.02 mm difference has no practical significance at this stage.

## Motor and load assumptions

For an entire 5 kg uniform arm with a horizontal centre of mass 275 mm from the joint, static torque is 13.49 N·m. A forearm, vertical axis or different balance point requires a separate model. Do not count the complete gearbox as part of a 5 kg moving arm without weighing everything. The connected prototype alone may exceed that mass. Neither prototype is cleared for a moving elbow.

The original 14.5 N·m running and 22 N·m design checks are comparison cases. With an assumed 85% efficiency per stage (72.25% overall), they require about 0.50 and 0.76 N·m at 120–200 rpm for 3–5 rpm output. Efficiency is unmeasured. At 60% total efficiency the 22 N·m case needs 0.92 N·m before acceleration. Obtain a speed–torque curve for the actual 24 V motor, driver and current setting. A holding torque value cannot establish running margin. For standalone tests the same load cases demand much higher input torques. At 14.5 N·m output, 5:1 needs 3.41 N·m and 8:1 needs 2.13 N·m at 85% efficiency. A 1.26 N·m holding-torque motor cannot provide these on its own.

## Where the design is sensitive

Using a nominal PA6-CF modulus of 4.5 GPa and Poisson ratio of 0.38, the pitch-point line contact model uses one loaded tooth pair per planet and the driving sun tangential force. Modelled stress is proportional to the square root of force divided by effective width and curvature radius. The output table screens the sun/planet interface. The estimate for axle bending uses a simply supported 8 mm section and twice the normal force at the centre. The formulas and all scenarios are in source/loads.py.

| Final stage, 70% effective width | Core40 MPa | Duo40 MPa |
|---|---:|---:|
| 14.5 N·m, two planets carrying | 36.35 | 38.17 |
| 14.5 N·m, one carrying | 51.41 | 53.99 |
| 22 N·m, two carrying | 44.78 | 47.02 |
| 22 N·m, one carrying | 63.33 | 66.50 |

The earlier project's 45 MPa contact reference is unverified for a specific print. Even against that assumption the two-planet Duo40 design case exceeds it. One-planet loading exceeds it even at 14.5 N·m in both designs. Do not infer working load, fatigue life or shock rating from these numbers. Remaining checks include tooth-root bending and fatigue, layer adhesion, pin fit, bearing retention, wear, housing twist, screw preload and relaxation, hex contact pressure, arm bending moments and brake sizing. The two output bearings are adjacent. An external arm pivot should react overhung loads.

## Bench sequence

1. Confirm a mechanically supported horizontal test rig, guards, controlled torque limit, independent restraint and working emergency stop. Keep the robot arm detached. Have the real printed load path, electrical protections and bracket reviewed before powered tests.
2. Hand-turn the full assembly in both directions. Inspect every planet for binding, worn tips and edge-only marking. Check that the input, intermediate and output turns agree. Marking can identify poor contact but cannot prove equal sharing.
3. Check retention, axial end play, bearing temperature, no-load draw, noise and reversal play at low speed. Measure input and output speed separately. Confirm no skipped steps on starts and stops. Inspect after conditioning the nylon at service temperature and humidity.
4. Use a guarded torque brake or dynamometer. Increase load only within reviewed limits. Record measured torque, efficiency, lash and temperatures in bench.csv. Stop on creep, loosening, rubbing, cracked roots, heating, stalls or changes in noise. The two comparison torques above are not instructions to apply those loads.
5. Establish endurance at the intended duty cycle. For gravity service verify a suitable normally engaged brake and independent mechanical catch with a captive load, including power loss and gearbox failure. Keep people out of the sweep and drop zones. The drive can back-drive.

[Stepper motor speed and torque](https://www.orientalmotor.com/stepper-motors/technology/speed-torque-curves-for-stepping-motors.html) · [Brake applications in robotics](https://www.mayr.com/en/lp/robotics-and-automation) · [Slicer thin-feature behaviour](https://help.prusa3d.com/article/arachne-perimeter-generator_352769)
