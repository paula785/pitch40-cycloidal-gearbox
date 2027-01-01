# Building Print40 R5

**Prototype only.** Use a fixed guarded test stand. A real joint needs independent support, a brake or positive mechanical restraint for loss of power, a guard and a load-specific review. No robot attachment is assumed. The output is a flange, not a NEMA 23 shaft replacement.

Dimensions are millimetres. Look from the output toward the motor, with +X to the right. Positive Z runs toward you, starting at the motor face. All installed dimensions are nominal. Check every fit on the cooled and conditioned material before closing a stage.

## 1. Print in this order

1. Start with gauges 01, 02 and 10 for motor, arm and frame. The Ø84 arm template has four Ø6.6 holes on Ø68. The frame template is eight Ø5.44 holes on Ø95. Confirm the two patterns and the Ø120 housing physically fit. Do not print production gears until the support hardware is in hand.
2. Check the stock hub with 03 and 15. Confirm a real screw passes each of the four holes. The hub and A_sun base must both slip into the same circular jig without rocking. Use 13 for the small nut sockets and 04 for the axle. Test 05 with 608 bearings, 06/07 for the 61907, 11/12 for the 61810s and 14 for the small pilot journals. Verify the shoulders touch only the intended race. Reject loose or distorted bearing seats. Check local press requirements with the supplier. Do not force a bearing through the balls.
3. Test 08 against each 09 socket. Choose the smallest total slot clearance that seats reliably by hand without cracking. Use 16 and 17 to check the alignment keys. Print long keys flat with no bow. The longest part needs 205 mm of usable bed length plus any brim. The largest circular jig is Ø126.
4. For each stage use its test jig with a 3 mm ring, one 3 mm sun and three A or four B matching planet slices. Let the ring rotate in the rim and turn the sun by hand. With carrier fixed this checks mesh freedom only. See the [A](inspection/A_clocking.svg) and [B](inspection/B_clocking.svg) sheets. Print at actual size and check the 100 mm bar. Try standard first, 0.18 if binding or 0.09 only after measuring excessive clearance. The numbers describe the theoretical total transverse clearance per mesh. Use the whole matching set in that stage. Do not change the sun or ring to tune backlash.
5. Follow [prints.csv](prints.csv). STL orientations are ready for the bed. The journal points up on both carriers. Plate pads and bridge posts also print up. Flip the plates during assembly. The output flange socket prints upward. Only production STLs go into the reducer. The files in selection replace their namesakes when deliberately selected. Exclude the fit jigs and all alternatives from the standard count.

## 2. Calibrate the print process

The proposed grade is [Fiberon PA612-CF15](https://fiberon.polymaker.com/wp-content/uploads/TDS_FIBERON-PA612-CF15_V1.1_EN.pdf). Use a hardened 0.6 mm nozzle, a compatible hot end and dry feed. Follow the current supplier sheet and printer limits. The sheet specifies 250–300 °C nozzle, 40–50 °C bed, fan off, drying at 100 °C for 10 h and annealing at 100 °C for 16 h for the tested conditioning. Use appropriate dedicated equipment, ventilation and material handling. Measure after all thermal and moisture conditioning. Never anneal an assembly.

Start with variable-width perimeters, 0.62 mm nominal extrusion width, six walls and solid infill. Check perimeter continuity at every tip. Use 0.20 mm layers on parts with even tenths. On A_sun, A_carrier, B_carrier, A_divider and N_flange check the fine layer schedule in the engineering notes. Seats and shoulder heights are more important than global scale. Tune holes and extrusion independently. Inspect the nine files flagged in [roofs.csv](inspection/roofs.csv), especially recessed nut floors and bearing lands. A toolpath generated without support does not prove that a physical bridge will be flat. Use removable local support if needed and recheck fits. Discard warped parts or damaged roots.

## 3. Prepare the rotating cages

Use [Viewer.html](../Viewer.html) for orientation. The rear is the motor end. Each stage has a bridge with tall columns, a thin plate with integral pads and a thicker carrier with a journal. Dry-build the stack and check the 608 pilot OD seats across the plate and carrier without a step. The receiving plate has a through opening. The deeper member has a 1.90 mm pocket. Confirm a pilot bearing is retained and the adjacent sun turns without binding.

1. Seat a 608 flush in each end of every planet. Install three Ø8 × 40 pins in the A bridge, four Ø8 × 70 in B. The rear pocket is 5.2 deep below the bridge face, with another 0.8 of raised land. Each pin end has a nominal 5 mm engagement measured from the plate face. Seat the M4 cage nuts in the rear pockets.
2. Slide planets onto the pins. Their inner races contact the raised lands when displaced axially. Fit the thin plate with its pads facing the planets. No separate thrust washers. Check nominal 0.4 total axial freedom and verify the outer races and shields do not rub the pads.
3. **B only.** Seat four M5 output nuts in the thin plate through hexagons, flush against the carrier side when assembled. Retain them temporarily during handling so none can fall into the gears. Verify a screw reaches each nut before closing the cage. The front 608 pilot is distinct from the planet bearings.
4. With the centre pilot installed, close each cage using the three M4 × 45 screws from the A carrier side or the four M4 × 75 from B. Support the correct races during assembly. Seat evenly without crushing the polymer. Check heads below the front face and screw ends clear of the rear. Spin each planet and check end play before loading the housing. No tightening torque for a steel joint should be assumed valid for these seats.
5. On the rightmost A planet at home, one tooth points right toward the ring and its opposite space faces the sun tooth. Stage A has odd planet tooth count. For B a space faces the sun and the opposite space faces the ring. The home sun tooth points to +X in both cases. Use the clocking templates and check all planets can mesh simultaneously. Never draw a misphased cage into place with bolts.

## 4. Close the housing

| Z | Component and operation |
|---|---|
| 0–7 | Seat the four M5 nuts and mount M_mount to the NEMA 23 on a 47.14 square. Confirm the Ø38.30 pilot seat. The two long keys begin near Z4. Insert them progressively as the stack grows |
| 8.5–29 | Centre the metal hub and flat sun base in the removable 15 jig. Four M4 × 10 screws enter from the motor side into nuts facing the teeth. See [M3 option](BUY.md) if necessary. Remove the jig. Fit the hub at Z8.5 with the front face at Z21.5. The shaft must end short of this flat face. Confirm the set screws land on the actual shaft and flat. Measure sun runout |
| 7–29.6 | Fit M_shroud over the drive. The eight rear M5 × 100 tie screws will seat on Z0 and project 5 mm behind it |
| 29.6–80.2 | Fit A_ring and the A cage. Bridge rear Z30, thin plate main face Z67 and A_carrier rear Z72.2. Guide the A sun tip into the centre 608. Rotate by hand throughout |
| 80.2–91.8 | Install the 61907 in A_cup from the front. Guide the cup over the integral B sun. Check both race seats at Z81.8. The rear carrier shoulder limits forward motion. The A sun pilot shoulder limits rearward travel through the pilot and hub. Check end float without preloading the motor |
| 91.8–100.4 | Fit A_divider with eight B nuts facing rear and eight A nuts in front. B ties are offset 22.5° from A. Close A evenly, check every interface and rotate |
| 100.4–182.4 | Fit B_ring, engage B planets with the integral sun and centre its tip in the B pilot. B bridge starts at Z100.8. Plate main face Z167.8, carrier rear Z173. Verify the output nuts are still seated |
| 182.4–203 | Install B_cup and first 61810 at Z184, matching inner and outer printed spacers at Z191 and second 61810 at Z196. Check spacer heights together. Reject seal contact or mismatched spacer heights |
| 203–218 | Fit B_frame with eight M5 frame nuts facing the lid. Fit B_lid at Z208.2. Check both keys are within their shallow end pockets. Install eight M5 × 120 from the front to the divider. Head seats at Z212.2. Check that the heads finish below the front surface |
| 203–244.5 | Seat N_sleeve against the front inner race. Fit the stationary bracket before the output flange where required. Put four M6 nuts in the rear flange seats. Engage the pilot and four dogs at Z228. Insert four M5 × 70 screws into the B plate nuts. Tighten gradually and stop if bearing drag or runout increases |

Measure the actual axial stack before selecting external fasteners. The Ø95 stationary M5 frame pattern needs about 14 mm projection into the lid to engage the nuts and leave the tips clear of the cup. The rotating M6 arm pattern needs about 11.5 mm projection into the flange. The 10 mm nominal space between lid and flange must include movement, runout and clearances. A bracket must keep clear of the rotating parts. Side loads, overturning moment and any external support must be evaluated for the real joint.

## 5. Guarded bench qualification

Keep the arm off. Provide enclosure, independent support, a restrained torque fixture, remote stop and safe isolation of electrical and stored energy. Mark hub, screws, keyed seams and races for slip. Provide independent fall protection before contemplating a gravity-loaded joint. [Robot holding brake context](https://www.mayr.com/en/lp/robotics-and-automation).

- With power isolated, turn through 40 input turns both ways. Check one output turn in the same direction, no tight spots, free pilot motion and correct axial restraint. Record backlash under equal reversal torque.
- Run slowly without load behind the guard. Measure actual input and output motion, current, drag and temperature. Check for missed steps, progressive heat, migration, vibration and debris.
- Use an independently rated torque stand. Start at low resistance and inspect after each step. Measure mechanical power at both ends. Check contact markings across several planets in each direction. Examine the carrier shoulders, pilot fits, socket wear, tooth roots and printed interfaces. A marking pattern cannot prove equal load sharing.
- Stop on slip, creep, wear debris, increasing play, heating, cracking or binding. Set acceptance limits from the real application before increasing load. The 14.5 and 22 N·m scenarios are calculations only. No proof or endurance test at those torques is authorized by the CAD analysis. A full load test requires independent review and rated protection.


