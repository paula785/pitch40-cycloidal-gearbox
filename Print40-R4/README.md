# Print40 R4  |  40:1 coaxial planetary reducer

**Bench prototype for a NEMA 23.** All bespoke shapes print on an FDM machine. Every metal item is an unmodified commercial component. No lathe, mill, custom shaft, drilling metal or cutting threaded rod. Assembly still needs measurement, fit trials, hex keys and external circlip pliers.

![R4 section view](cutaway.png)

### What I would build

Use the metal hub, standard planets and 0.08 mm drive slots first. Start on a guarded fixed bench, with an independently supported output. An arm installed at an elbow changes both the working torque and the load on the shoulder. The joint and its bolt pattern remain unconfirmed. No safe working torque has been established.

| Item | Nominal design |
|---|---|
| Drive | Fixed 84T ring with 12T sun → 8:1, then fixed 64T ring with 16T sun → 5:1. Same direction overall |
| Envelope | Ø120 × 206 mm motor face to flange face. Rear tie heads add 3.6 mm. No motor, brake or arm included |
| Estimated mass | 2.31 kg including stock parts, with about 1.42 kg solid Fiberon PA612-CF15 |
| Input | 47.14 mm square, Ø38.30 pilot hole. Commercial Ø8 hub. Verify actual motor projection and flat |
| Fixed mount | Eight M5 on Ø95, front face. Maximum nominal gap behind rotating flange 10 mm |
| Moving output | Ø84 flange, four M6 on Ø68, detachable four-lug drive. No Ø8 output shaft |
| What is checked | 171 assembly bodies, STEP re-import, fit models, static interference, swept envelopes, sampled tooth motion. No physical prototype yet |

### Start here

1. Open [Viewer.html](Viewer.html) in a recent WebGL2 browser. Run, orbit, explode, isolate a stage or scrub through 40 input turns. The colours identify parts. All print files use one material.
2. Read [Engineering and comparison](ENGINEERING.md) and [Buying in Egypt](BUY.md). Confirm purchased dimensions before committing filament.
3. Follow [Build and inspection](BUILD.md). Print only the relevant [fit gauges](fit/) first. Use the flat templates at actual size and check their 100 mm bars.
4. Use [prints.csv](prints.csv) for copy counts and [stock.csv](stock.csv) for purchases. [BOM.csv](BOM.csv) includes estimated masses. [placement.csv](placement.csv) uses millimetres and radians. [Assembly STEP](assembly/Print40-R4.step) and [individual STEP](step/) use assembly orientations. The flange STL is turned over for printing.
5. The [selection](selection/) directory contains replacement sizes. The [D input](D-input/) is an optional fit prototype. Exclude those folders and the gauges when counting a standard assembly.

[Validation log](inspection/checks.txt) · [Load cases](inspection/loads.csv) · [Bench record](bench.csv) · [Reproduction](REBUILD.md)
