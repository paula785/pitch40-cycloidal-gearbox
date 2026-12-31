# Print40 R5  |  Supported planetary reducer

**40:1 · Ø120 housing · 244.5 mm motor face to output · 2.75 kg estimated.** This is a development unit for a guarded fixed bench. No verified lifting capacity, fatigue life, accuracy or efficiency. Do not use it to restrain a gravity-loaded arm.

![Cutaway of the two planetary stages](cutaway.png)

### First steps

1. Open [Viewer.html](Viewer.html) locally in a WebGL2 browser. Select A or B to see the gearing, or run 40 input revolutions. Use the [assembled STEP](assembly/Print40-R5.step) for fit planning.
2. Check [hardware availability](BUY.md) and [mounting dimensions](BUILD.md) first. The motor is a NEMA 23 with an 8 mm shaft. The rotating output is an Ø84 flange, four M6 on Ø68. The stationary mounting pattern is eight M5 on Ø95.
3. Print the [fit kit](fit/) in stages. Check the actual stock parts, printed fits and tooth mesh. Use [prints.csv](prints.csv) only after fitting. All custom parts are FDM. All metal items are unmodified stock.
4. Read the [engineering review](ENGINEERING.md) before a load experiment. Record observations in [bench.csv](bench.csv). No motor, brake, guard, arm bracket or external mounting screws are included.

### What is new

| Change since R4 | Result |
|---|---|
| Both suns now extend into 608 pilots in their moving carriers | No unsupported free tips. Fit and coaxiality are critical |
| 9 / 27 / 63 teeth in A and 12 / 18 / 48 in B | Wider tooth tips on both stages. Nominal contact ratios are lower |
| Plate-mounted thrust pads and long alignment keys | 29 printed pieces across 23 standard STL files. No loose thrust shims, printed buttons or circlip |
| Wider gears and thicker carriers | More calculated contact margin, with 38.5 mm and about 0.43 kg added |
| Recessed output fasteners and interchangeable four-lug socket | 10 mm gap for a separate frame, 0.06 mm default total slot clearance |

Use [BOM.csv](BOM.csv) for parts and mass, [stock.csv](stock.csv) for purchases, [selection](selection/) for replacements and [source](source/) to modify the design. [Rebuild and validation instructions](REBUILD.md) describe the tests and CAD export. The design is a self-contained assembly. Do not swap R4 and R5 files even where names match.

