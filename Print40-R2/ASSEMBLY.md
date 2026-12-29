## Assembly sequence

Use [BOM.csv](BOM.csv) for the exact part IDs. In the viewer select Assembled and set Explode to zero to see true positions. In the cutaway, the front side of selected parts is hidden. The motor sits at the left. Positive Z runs toward the arm. Display colors indicate function, not material. Fasteners are simple solid envelopes.

### 1 • Lay out the stationary stack

| Layer from motor toward arm | Z range, mm |
|---|---|
| M_motor_mount | −8 to 0 |
| A_ring / A_support / A_retainer | 0–32 / 32–43 / 43–45 |
| B_ring / B_support / B_retainer | 45–82 / 82–91 / 91–93 |
| C_ring / C_support / N_frame_plate | 93–155 / 155–181 / 181–191 |
| N_arm_flange | 195–207 |

Use eight M5 × 220 studs on Ø110. Leave about 14 mm projecting behind the motor mounting face and 7 mm in front of the stationary face. If pre-cut studs are unavailable, ordinary M5 threaded rod can be hand-cut and deburred with nuts pre-threaded. Each end uses one washer and one nut. Keep threads out of bearing bores.

Each of the seven interfaces at Z = 0, 32, 45, 82, 93, 155 and 181 has two 4 × 10 steel locators. Start on the X axis and alternate X and Y. At 45 and 93 the dowels pass through the thin retainer and into the support. Dry-stack the stationary parts first. Verify that all faces close without pin bottoming and rings remain round with light tie pressure.

### 2 • Build the three planet cages

![Final stage with five planets](stage-C.png)

| Cage | Roller bearings | Ground pins | Carrier screws | Inner-race shims |
|---|---|---|---|---|
| A | 8 × 625 | 4 × Ø5 × 25 | 4 × M4 × 25 | 8 × 0.5 mm |
| B | 8 × 625 | 4 × Ø5 × 30 | 4 × M4 × 30 | 8 × 0.5 mm |
| C | 10 × 608 | 5 × Ø8 × 55 | 5 × M4 × 55 | 10 × 0.5 mm |

1. Match two bearings to each planet. Seat one flush in each face, pressing only on the outer ring. Verify both rotate freely. Use straight, smooth pins selected for sliding assembly through the actual inner races. An oversized press dowel can damage the bearings. Check diameter before ordering multiples.
2. Insert M4 nuts into the motor-facing bridge pockets. Set the pins into the blind bridge sockets. Place one thin shim on each pin, then a planet and one more shim. Shims should touch only the inner rings. The nominal stack allows 0.2 mm total float. Measure before changing shim thickness.
3. For C only, install the five M5 drive nuts into the rear face of C_carrier now. Hold them in their pockets during assembly. Check that each stays below the face. Fit the carrier over the pin tips and align the posts. Secure it from the arm side with the specified M4 screws. Confirm both ends of each pin are supported and no screw projects past the bridge.
4. Check all planets turn independently. The A and B carriers have integral sun gears extending forward. Check them for wobble. Do not apply bolt torque values intended for metal joints to nylon. Establish preload on representative printed coupons and inspect for creep.

### 3 • Assemble from the motor end

- Capture four M5 nuts inside M_motor_mount. Fit the motor using screws selected for the real motor flange. End the screws flush with the inner face to clear the moving cage. With power isolated, install the D sun with its smooth boss facing the motor. Verify shaft engagement, absence of rubbing, and that the motor register seats. The input sun is trapped between the motor and first carrier after assembly.
- Add A_ring and slide in cage A with the bridge first. Rotate each planet gently to line up both gear meshes. Use the printed [A](inspection/A_clocking.svg), [B](inspection/B_clocking.svg) and [C](inspection/C_clocking.svg) sheets at a verified 100 mm scale. At the illustrated home position there is a sun tooth and a ring tooth on +X. Stage B alternates planet phase by half a tooth between adjacent planets. Do not force a planet into place. The next integral sun can rotate during insertion.
- Install A_support and a 6811 bearing over the A carrier journal. The 55 mm bore clears the B sun. A_retainer captures the outer ring. Apply force only to the ring that is being fitted and support the opposite side of the assembly. Repeat the sequence using B_ring, cage B, B_support, 6808 and B_retainer. Confirm free hand motion after each layer.
- Insert C_ring and cage C. Install C_support and the first 6807. Slide C_bearing_inner and C_bearing_outer into the corresponding races, then the second 6807. The two spacers should match in height and must not rub the bearing shields. Check the 17 mm bearing centre spacing and free turning. This bearing pair supports the carrier. Verify the external arm moment separately or use an independent arm pivot.
- Capture the four M5 nuts behind N_frame_plate. Fit this cover, then slide C_nose_spacer over the journal. Finish the tie rods in a cross pattern in small increments. Check roundness and drag after tightening. Use suitable anti-loosening measures compatible with the plastic.
- Fit the stationary robot bracket **before** adding the rotating flange. Check all mounting screws are flush and clear the rotating envelope. Insert five Ø5 × 16 drive dowels into the journal face. Seat four M6 nuts in the back of N_arm_flange. Align the five dowel holes and tighten the five M5 × 55 hub bolts evenly into the trapped C nuts. The smooth dowels carry torque. The bolts clamp the stack. Check engagement, dowel depth and bearing freedom as the gap closes. Adjust by reprinting the nose spacer if needed. Do not pull an inaccurate stack together by force.
- Measure actual end float and runout. The arm fasteners must not project through the back of the flange. Leave the real arm disconnected until the independent safety and load tests pass.

