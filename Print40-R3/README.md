# Print40 R3 | Two 40:1 planetary reducers

**Start with Core40 for a fixed test bench.** Choose Duo40 when you need separate gearboxes you can combine or test individually. All custom parts are printed. Metal parts are commercial bearings, fasteners and one standard motor flange hub. A printed input for the matching D shaft is included as a trial option.

[Open the build guide](ASSEMBLY.md) · [Source hardware in Egypt](EGYPT.md) · [Review the load limits](ENGINEERING.md) · [Record bench results](bench.csv)

| Folder | Arrangement | Body Ø | Face to face | Estimated mass | Printed pieces |
|---|---|---:|---:|---:|---:|
| [Core40](Core40/) | Integrated 8:1 → 5:1 | 158 mm | 270 mm | 5.08 kg | 82 |
| [Duo40](Duo40/) | Connected 5:1 → 8:1 | 158 mm | 351 mm | 6.60 kg | 91 |
| [Unit5](Unit5/) | Independent 5:1 | 158 mm | 185.5 mm | 3.34 kg | 48 |
| [Unit8](Unit8/) | Independent 8:1 | 158 mm | 195.5 mm | 3.44 kg | 45 |

Mass assumes solid PA6-CF at 1.15 g/cm³ and simplified stock parts. Add the motor, external arm pivot, bracket, brake and guards. The 40:1 units exceed the earlier 5 kg whole-arm mass budget if carried on the arm. Their size and weight make them fixed test-bench candidates. No physical torque or endurance rating exists. Keep loads independently supported.

## Core40 • integrated

![Integrated reduction with the second sun printed on the first carrier](Core40/cutaway.png)

One motor drives both stages. The 8:1 carrier continues into the next sun as a single part. The final 5:1 stage uses four planets. [STEP](Core40/assembly/Core40.step) · [Print list](Core40/prints.csv) · [Hardware](Core40/stock.csv) · [Viewer](Core40/Viewer.html)

## Duo40 • connected

![Complete connected 5 to 8 assembly](Duo40/cutaway.png)

One 5:1 revolution drives one turn of the 8:1 sun through four M6 screws. Eight external ties and the printed shell hold both cases stationary. At 200 rpm input the intermediate flange runs at 40 rpm and the final output at 5 rpm. The connected STEP contains both gearboxes, the flange joint and the fixed shell. The standalone folders give each box its own motor interface.

[Connected STEP](Duo40/assembly/Duo40.step) · [Combined print list](Duo40/prints.csv) · [Combined hardware](Duo40/stock.csv) · [Viewer](Duo40/Viewer.html) · [5:1 STEP](Unit5/assembly/Unit5.step) · [8:1 STEP](Unit8/assembly/Unit8.step)

## First use

1. Download the full package, extract it and open **START_HERE.html** locally. Any Viewer.html can also run alone in a recent desktop browser with WebGL 2. Use the slider for ideal motion. Bearing internals and driver details are simplified.
2. Confirm motor, frame, arm and hardware with the fit samples before long prints. Use the STL files in **print** at their supplied orientation and in the quantities in prints.csv. Fit samples are separate. Never load the samples.
3. Read the assembly and engineering notes before building. Start with a guarded, restrained bench and no arm attached. The output is a flange with four M6 holes. NEMA 23 refers to the motor input only.
4. For design changes, see [rebuild instructions](source/REBUILD.md). No physical tests have been performed.
