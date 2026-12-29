## 04 • Shop review before ordering

**Release condition.** STEP shows basic sizes, theoretical edges and simplified tap drills. Define bearing fits, shoulders, corner relief, surface finish, axial retention, thread engagement and preload before ordering metal. Cam bearings, pilot bearings, input and interstage bearings and carrier pin joints need documented retention. Several seats are straight cylinders without snap-ring grooves. Do not rely on friction in nylon. Design positive retainers or qualified inserts for the chosen process, update mating parts and repeat interference and pull-out checks. This is a bench design, not a production drawing set.

| Interface | Nominal detail in mm |
|---|---|
| M01 motor | 47.14 square, four M5 taps, Ø38.2 × 2 register. Verify actual Ø8 shaft with 0.5 flat and 21 projection before cutting A crank |
| M01 and M03 frame | Eight M8 on Ø126 at 22.5° start. Support both ends. Allow access to ties |
| M02 | Six blind ring bores on motor side, nine on arm side. Zero angle on +X |
| M03 and M04 | Two 6010 bearing envelopes 50 × 80 × 16, centres 20 apart. PCD94, six M5 × 16 flush screws. Check head clearance |
| M05, M06, M07 | Matched 4 mm inner and outer spacers and selective 6 mm clamp ring. Verify stack to prevent unintended preload |
| M08 to hub | Ø22 pilot. Six M6 × 25 socket head screws on Ø35. Check bottoming before tightening |
| Arm to M08 | Eight M8 blind taps, 11 thread depth target, Ø98 circle from 22.5°. Keep access to the parking port at X +47, Y 0 |
| Ties | Eight M6 × 276 rods, sixteen nuts and washers, eight matched tubes per stage. Clamp through tubes |

See [parts](parts.csv), [additional hardware](hardware.csv) and [placement translations](placement.csv). Positive Z runs toward the arm. M01 spans −18 to 0, A 0 to 56, M02 56 to 76, B 76 to 224 and M08 268 to 284. Rod ends are −29 and 247. Roller dimensions apply after coating. Validate the 0.04 mm diametral sleeve fit with the actual ground shafts under heat, contamination and load.

## 05 • Dry assembly sequence

1. Establish common plate datums. Inspect the paired ring bores, tie lengths and axial stops. Match-ream bridge and carrier patterns. Select appropriate locating and removable fits for the stationary shafts. Check the stack closes without bottoming pins.
2. Trial-fit A to the motor and B to the A double-D socket. Check runout, axial float and extraction. Confirm crank phase at 180°. The local crank STEP frames start at the motor end.
3. Build each rotating cartridge in a fixture. Slide the rear bridge over the input end. Fit each bearing-equipped disc from its own end of the crank. Fit two 61807 per disc flush at the two faces. A bearings are adjacent. B has a 46 mm clear inner span. Apply fitting force only to the ring being fitted.
4. At the shown phase the motor-side disc centre is +6 on X and the arm-side centre is −6. Align the hole patterns about their respective centres. Disc 2 includes its tooth phase. Do not rotate it a second time. Slide the paired output sleeves with 0.5 mm separators into the bores on temporary guides. Pass the six carrier pins through the sleeves into the bridge. Locate the shaft nose in the 6002 pilot. Check end float and retention before removing guides.
5. Fit the stationary ring around each cartridge with parallel axles. From the motor side each axle carries the 7.2 mm fence, first sleeve, 0.5 mm separator, second sleeve and 17.2 mm fence. Sleeves are 15.3 mm long on A and 61.3 on B. Keep adhesive off moving surfaces.
6. Fit M01 and the input 6004. Bring A, its shroud and tubes together with M02 and its 6010. Engage B through the double-D without axial force. Add B, its shroud, tubes and M03. Fit the pair of 6010s, matched spacers, keeper, clamp ring and flange. Verify bearing adjustment and end float separately from tie preload. Tighten the ties progressively in a cross pattern to reviewed loads. Check free motion after each step.
7. S01 is a separate Ø8 parking tool. At the aligned position with power isolated, the axis stopped and the arm independently supported, insert through M08 and M04 into M03. Provide mating fixture access and an interlock preventing startup while inserted. Store separately. It has no automatic action or certified holding rating.

## 06 • Acceptance before carrying an arm

**Do not suspend the arm from this prototype.** Provide independent gravity protection for the actual frame. Specify a spring-applied power-off brake for the worst torque, stop energy and duty, plus a secondary catch independent of the drivetrain. A motor brake alone cannot catch a downstream break. The brake, catch, controller interlock and frame are external requirements. Keep people clear of the fall and pinch zones.

- Have a mechanical reviewer check the fixture, material data, shaft transitions, retention, expansion and fit drawings. Verify frame deflection from reducer weight and motor reaction. Resolve every bearing's combined radial, moment and axial loads using the real offsets and duty. Bearing count alone cannot validate a joint.
- With the motor disconnected and mechanism guarded, hand-turn at least 40 input revolutions in each direction. Check for one output revolution, tight spots, migrating pins or axial movement. Record breakaway torque and flange end float.
- Use a restrained bench dynamometer with torque limiting, guarding and emergency stop. Start unloaded. Record speed, torque, current, temperature, play and movement. Stop on rubbing, seizure, loose joints, increased drag, abnormal heating, debris or lost steps. Increase only through approved test steps. Include both directions, starts, reversals and dwell.
- Verify continuous 14.5 N·m at the intended duty and ambient conditions. Inspect contact width. Reserve 22 N·m for separate controlled qualification after lower loads and retention pass. Verify no permanent deformation or change in play. Repeat after humidity exposure, creep dwell and representative endurance cycling. No lifetime is claimed.
- Use a captive surrogate load to test power loss, brake, catch and controller faults. Keep the actual arm supported until all acceptance criteria and review pass. Use [the test record](inspection/bench_log.csv).

## 07 • Evidence and references

The [static report](inspection/static.txt) covers 196 STEP solids at one position. [Motion checks](inspection/geometry.txt) use actual disc STL outlines at each half degree of input rotation over one output revolution per stage separately. These checks exclude out-of-plane errors, deflection and unmodeled hardware. The [source notes](source/REBUILD.txt) explain regeneration.

This independent implementation uses the application in [the reference repo at fefd04a](https://github.com/moaaz9222/nema23-40to1-cycloidal-gearbox/tree/fefd04ad34af45ee2d69da8ba606ef6f44ce592c) and its [45 MPa material assumption](https://github.com/moaaz9222/nema23-40to1-cycloidal-gearbox/blob/fefd04ad34af45ee2d69da8ba606ef6f44ce592c/generate_40to1_design.py#L42-L50). Further reading includes [cycloidal profile and load analysis](https://www.mdpi.com/2076-3417/9/19/4099), [SKF bearing location guidance](https://www.skf.com/group/products/super-precision-bearings/principles/bearing-selection-process/bearing-interfaces/axial-location-of-bearing-rings) and [spring-applied brake applications](https://www.mayr.com/en/lp/robotics-and-automation).
