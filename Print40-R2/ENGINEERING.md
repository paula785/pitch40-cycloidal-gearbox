## Engineering limits and test plan

**Prototype only.** All numbers below are calculations or digital geometry checks. No printed unit has been load tested. No continuous, shock or lifetime rating is claimed. The heavier R1 used eccentric shafts, external sleeves and large metal plates. R2 uses three fixed-ring planetary stages to avoid machining those parts.

### Torque and motor

For a 5 kg arm with its balance point 275 mm from the pivot, horizontal gravity torque is 13.49 N·m. Measure the real arm. Each additional 10 mm of offset adds 0.49 N·m. Each 100 g added at the tip adds 0.54 N·m. The original 14.5 N·m running assumption leaves about 1.01 N·m for acceleration, cables and other external resistance. Ideal arm inertia alone is 0.504 kg·m², so 2 rad/s² uses that entire difference.

The 22 N·m design case provides a 1.52 ratio to the estimated running load. The reduction is (1 + 84/36) × (1 + 72/36) × (1 + 60/20) = 40. At assumed 85% efficiency per stage, combined efficiency is 61.4%. The motor would need about 0.59 N·m for 14.5 N·m output or 0.90 N·m for 22 N·m output before acceleration and additional losses. These are required operating torques. Verify the actual 24 V driver and motor at 120–200 rpm and at startup. Do not use a holding torque specification or an untested current setting as proof.

### What changes the result

The [screening table](inspection/loads.csv) uses an assumed 4.5 GPa modulus and 0.38 Poisson ratio for both nylon parts. The input force is applied at the sun pitch radius. The local calculation uses 25° pressure angle, pitch-point involute curvature, elastic line contact, simple pin bending with a centre load and either full width or 70% effective width. Each planet is assumed to transmit one active tooth pair per interface. The number of loaded planets is a sensitivity case. Printed pitch errors and deflections determine actual sharing.

| C stage at 22 N·m | Pitch pressure, full face | At 70% face |
|---|---:|---:|
| Five loaded planets | 22.46 MPa | 26.85 MPa |
| Two loaded planets | 35.51 MPa | 42.45 MPa |
| One loaded planet | 50.22 MPa | 60.03 MPa |

At 14.5 N·m a single loaded planet at 70% face gives 48.73 MPa. Even the two-planet 22 N·m case is close to the original project's assumed 45 MPa benchmark. That benchmark is not a verified allowable for this print or a gear-life limit. Stage B can also exceed it under a one-planet edge load. If ink transfer or wear is confined to one planet or an edge, stop and correct pitch, bearing fits and alignment before increasing load. A marking test alone cannot quantify load sharing.

The calculation excludes tooth root fatigue, tip and end contact, actual anisotropy, layer failure, bearing life, motor shaft flat wear, carrier bending, shaft-to-flange slip, housing creep, combined moment, impacts and thermal drift. The output joint needs its own structural check. At 22 N·m five equally loaded drive pins on 12.4 mm radius would carry about 355 N each. Two loaded pins would each see about 887 N. Inspect the printed sockets for ovalization and cracks.

### Motion and tolerance

The [geometry report](inspection/checks.txt) tests STL sections over a repeating tooth engagement at 241 samples for each stage plus all home-position planet clockings. [Static checks](inspection/static.txt) cover nominal solid volumes at one position. Bearing internals, thread detail, motor body, mount, external load and printing deviations are outside those checks.

| Planet set | Transverse backlash per mesh | Minimum nominal flank gap | Approximate reversal at 550 mm |
|---|---:|---:|---:|
| Tight | 0.12 mm | 0.051 mm | 2.7 mm |
| Standard | 0.18 mm | 0.079 mm | 4.0 mm |
| Loose | 0.26 mm | 0.115 mm | 5.8 mm |

The reversal estimate sums the backlash divided by each carrier radius and the remaining downstream reduction. It excludes the motor D bore, journal and pin play, shaft twist, mounting error and tooth compliance. It is not measured repeatability. The [alternative check](inspection/alternates.txt) covers the replacement tooth profiles only. Printed geometry under humidity and load may close the nominal gaps. Do not fit tight planets to compensate for a loose output joint.

### Qualification before lifting

1. Verify hardware dimensions, wheel retention and runout, fastener retention, external support and printed material properties. A qualified mechanical review should cover tooth bending and the actual bracket loading before powered load tests. The 120 mm end pattern does not prove an existing bracket is strong enough.
2. With motor isolated, hand-turn through at least 40 input turns each way. Confirm one output revolution in the same direction, continuous motion, no contact with covers and no pin movement. Measure lash by locking the input and reversing a small known output torque.
3. Use a guarded restrained bench rig with torque limiting, emergency stop and no suspended arm. Check no-load current and temperature first. Increase only through approved load steps. Use a torque sensor or calibrated brake. Inspect marking compound transfer, sockets, temperature and backlash between steps. Stop on rising drag, missed steps, debris, cracks, softening or loose parts.
4. Test 14.5 N·m at the required speed, duty and service environment, including starts, reversals and dwell. Reserve 22 N·m for separate controlled qualification only after lower tests pass. Repeat after moisture conditioning and representative endurance cycles. Record results in [bench log](inspection/bench_log.csv).
5. Before gravity service, independently size and test a normally engaged brake, secondary catch and physical support with a captive test load. A motor brake alone cannot catch a failed gear. Never rely on self-locking, driver current or energized holding torque. Keep people clear of the fall and pinch zones.

### References

The [reference gearbox](https://github.com/moaaz9222/nema23-40to1-cycloidal-gearbox/tree/845ef78056dc53be397b519a3fc064bd2871bc06) supplies arm and motor assumptions. See [KHK gear geometry](https://d2t1xqejof9utc.cloudfront.net/files/227482/gear_guide1.pdf#page=122), [SKF 61811 bearing](https://www.skf.com/uk/products/rolling-bearings/ball-bearings/deep-groove-ball-bearings/productid-61811-2RS1), [SKF 61807 bearing](https://www.skf.com/uk/products/rolling-bearings/ball-bearings/deep-groove-ball-bearings/productid-W%2061807-2RS1), [stepper speed and torque](https://www.orientalmotor.com/stepper-motors/technology/speed-torque-curves-for-stepping-motors.html) and [robot brake applications](https://www.mayr.com/en/lp/robotics-and-automation). None of these sources validates this prototype.

