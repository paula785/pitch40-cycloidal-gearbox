# Engineering decision

I chose an integrated 8 × 5 planetary reducer for a stationary test rig. Its first carrier is also the second sun, so there is no separate interstage coupling. The lower ratio at the output gives room for a Ø24 pitch sun, four planets, paired 608s and 48.6 mm of face width. Two spaced 61810 bearings locate the output. A pilot centres the flange while four dogs carry torque. Using supported pins keeps threaded fasteners out of the planet bearings. A separate robot joint bearing or support must take substantial side loads and overturning moments until the complete joint is analysed.

## What changed across the designs

| Design | Packaging, approximate mass | Decision |
|---|---|---|
| Pitch40 R1 | Ø214 × 313, 15.05 kg | Machined structure and cranks conflict with this build |
| Print40 R2 | Ø120 × 229 including hardware, 3.01 kg | Three meshes in series, 30 bearings, only 4 mm behind flange, printed D input |
| Core40 R3 | Ø158 × 270, 5.08 kg | Keep integrated carrier. Replace long axle bolts, simplify support and shrink shell |
| Duo40 R3 | Ø158 × 351, 6.60 kg | Best for separable 5 and 8 units. Extra faces and shaft connections cost length and mass |
| Unit5 and Unit8 | Individual R3 modules | Neither meets 40:1 alone |
| Moaaz original 4 × 10 PA-CF | Earlier project reports 6.32 N·m with clearance | Below the common running requirement |
| Moaaz V2 and V2.1 5 × 8 | Latest Ø120 × 260, about 3.35 kg | Improved stated system estimate from 16.69 to 17.46 N·m. Keyed parts and control of cam error remain build risks |
| Moaaz hybrid | Ø120 × about 192, 2.95 kg | Shorter with a purchased planetary unit. Availability, its play and cost enter the result |
| R4 | Ø120 × 206 from motor face, 209.6 overall, 2.31 kg estimated | Lightest of the complete quantified builds here. Fully printed gears and less nominal mesh travel. No keyed rod needed |

Sources include the [earlier family](https://github.com/paula785/pitch40-cycloidal-gearbox/tree/07c272d94cdc0c448f79a537f1ee0e2276b0861b) and [Moaaz V2.1](https://github.com/moaaz9222/nema23-40to1-cycloidal-gearbox/tree/898847565f2434a434f61b9c6e5493427242e429). Published envelopes use different end datums. Against the listed 260 mm, even the R4 hardware envelope saves roughly 50 mm. Estimated mass falls about 31%. At the earlier plastic density 1.15 g/cm³, R4 would still be about 2.48 kg. None of these comparisons establishes service life. Moaaz lists 83.4% efficiency and 5.68 mm nominal reversal for V2.1. R4 uses a more cautious efficiency scenario. Their capacity calculation and our pitch stress model are different methods. No claim of higher tested torque or efficiency is justified.

## Arm and motor

The whole 5 kg uniform, horizontal 550 mm arm gives 5 × 9.81 × 0.275 = 13.49 N·m, with zero additional payload. The previous 14.5 N·m running case leaves only 1.01 N·m for other demands. The ideal rod inertia about its end is 0.504 kg·m². Even 2 rad/s² acceleration would consume that difference before friction. The 22 N·m case is a short design check. If this gearbox is additional moving mass at 275 mm from another joint, its own weight alone adds about 6.23 N·m there. Never double-count a mass already included in the 5 kg. Recompute with actual centres, orientations, motor and acceleration.

At 3–5 rpm the motor runs at 120–200 rpm. At an assumed 85% per stage, 72.25% overall, 14.5 and 22 N·m require 0.502 and 0.761 N·m before additional acceleration. At 60% total these become 0.604 and 0.917. See [motor scenarios](inspection/motor.csv). Verify pull-out torque with the real 23HS5628-8.0, DM542, 24 V, current and temperature. A 1.26 N·m holding figure cannot establish moving torque. [Oriental Motor explains speed and torque curves](https://www.orientalmotor.com/stepper-motors/technology/speed-torque-curves-for-stepping-motors.html).

## Stress and compliance

The [calculation](source/loads.py) screens one loaded pair per active planet. Spread input torque equally over the active planets, divide by sun pitch radius and by cosine of pressure angle for normal force. The pitch pressure estimate is the square root of normal force times equivalent modulus divided by π, effective width and equivalent involute curvature radius. Equal materials give E* = E / [2(1−ν²)] with assumed ν = 0.38. The [full table](inspection/loads.csv) includes dry and wet XY modulus from the material sheet and the previous 4.5 GPa comparison case. Lower wet stiffness can reduce Hertz pressure while increasing deformation.

| Dry XY modulus 5.137 GPa, 70% effective face | Stage A MPa | Stage B MPa |
|---|---:|---:|
| 14.5 N·m, all planets share | 32.30 | 26.91 |
| 14.5 N·m, two active | 39.56 | 38.05 |
| 14.5 N·m, one active | 55.95 | 53.81 |
| 22 N·m, all share | 39.79 | 33.14 |
| 22 N·m, two active | 48.73 | 46.87 |
| 22 N·m, one active | 68.91 | 66.28 |

The earlier 45 MPa comparison threshold is unqualified for this filament. Both stages exceed it at 22 N·m on two planets at 70% width. Treat poor face contact, one-planet loading and sustained high torque as unresolved risks. For the dry two-planet case to stay under that comparison value at 22 N·m, effective contact needs roughly 82% of A and 76% of B. Use 85% as a development target for each, then measure actual sharing. A marking pattern alone cannot establish force balance.

At 22 N·m and two planets with 70% face, simple cantilever sun-root stress is about 23 and 18 MPa. This uses a full tooth height lever and extrapolated base chord, omits fillet concentration, fatigue, fibre orientation and planet load reversal. Model the 8 mm steel pin simply supported over cage gap + 5 mm with twice the normal load at midspan, E = 200 GPa. The B result is 130 MPa bending and 0.041 mm deflection, versus 260 MPa and 0.082 mm on one planet. The real two bearings apply loads nearer the ends. Plastic socket compliance and pin fit can still dominate. Specify actual pin strength and check end ovality. Two dogs sharing 22 N·m at 18 mm mean radius on a 10 × 6.5 mm face see about 9.4 MPa nominal bearing pressure. Edge loading and interlayer fracture can be much worse. No ratings for creep, fastener preload, life, brake, shock, temperature, bearing capacity or arm moment follow from these screens.

## Motion and tolerances

A uses 22° pressure angle and module 1.12. B uses 25° and module 1.50. Theoretical external contact ratios before rounding are 1.286 and 1.256. The nominal narrowest pre-rounding tip is 0.832 mm. An ideal 0.62 mm disk rolling in the printed material gives contour differences up to 0.041 mm in the plane. This is a geometry approximation only. Inspect sliced paths and actual teeth. [Option checks](inspection/options.csv) cover 121 positions per size. [Default checks](inspection/checks.txt) use sections of the exported STLs at all planet clockings and 241 positions per repeating tooth period. The smallest nominal centred gap is about 0.056 mm. In operation the loaded flank must contact.

For equal backlash j in the sun and ring meshes, the carrier reversal in radians is j divided by planet centre radius. The first stage is divided by five again. At 550 mm this gives 2.92 mm for j = 0.13 mm versus 3.09 for Core40 and 3.07 for Duo40. A centred four-dog drive with 0.08 mm total flank freedom adds roughly 550 × 0.08 / 23.5 = 1.87 mm if the clamp slips freely. The 4.79 mm sum excludes pilot translation, screw movement, bearing play, motor error, wear and torsional deflection. Do not use it as a positioning tolerance. Measure with a dial indicator and equal reversal torque.

[Static test](inspection/static.txt) checks modelled interference at home. [Envelope test](inspection/envelopes.txt) slices vertical extrusions between height changes and bounds radial sweep by centre separation, with independent post bounds. It delegates meshing pairs to the tooth check. Bearings are annular envelopes, the circlip reserves lug clearance and threads are plain cylinders. The smallest bearing fit bounds are around 0.02 mm. Temperature, shrinkage and printer error readily exceed those values. No model of this type verifies the printed fit.
