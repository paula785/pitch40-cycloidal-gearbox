# Materials and purchased parts

Use [stock.csv](stock.csv) for exact quantities. Every custom component is FDM. All steel is bought in its finished size. If a shop offers a longer pin or a different hub, decline that substitution. No shortening, grinding, tapping, key cutting or drilling metal is part of this build. Confirm actual availability before printing a gearbox. These links are sourcing leads, with imports identified where relevant.

## Printing material

My first choice for this trial is **Polymaker Fiberon PA612-CF15** throughout. Relative to common PA6-CF, lower moisture sensitivity matters for bearing seats and mesh clearances. It has useful stiffness, published dry and wet data and a density of 1.03 g/cm³. The [manufacturer data sheet](https://fiberon.polymaker.com/wp-content/uploads/TDS_FIBERON-PA612-CF15_V1.1_EN.pdf) gives dry XY modulus 5.14 GPa and wet 3.99 GPa. Its dry and wet Z tensile values are much lower than XY. Its coupon strengths are unsuitable as gear fatigue or wear ratings. Exposed fibres can abrade mating teeth. Check debris, compatible lubrication and wear rate before selecting a service material.

[Filament offered for import into Egypt](https://www.desertcart.com.eg/products/659876418-polymaker-fiberon-pa612-cf15-carbon-fiber-nylon-filament-1-75mm) · [Cairo engineering filament supplier](https://3dexpresscairo.com/product-category/filament/engineering-filament/). Allow around 2 kg initially for the 1.42 kg solid estimate, gauges, supports and reprints. Compare slicer mass before ordering. If a different grade is needed, repeat the calibration and load work.

## Vendor checks

| Component | Quantity | Source and acceptance check |
|---|---:|---|
| 608 | 14 | [Electrolik](https://electrolik-eg.com/product/ball-bearings-608/) or [Nabda](https://nabda-eg.com/shop/motors-mechanics-belts-pulleys-bearings-137/ball-bearing-608-4022). 8 × 22 × 7, uniform low drag |
| 61907 / 6907 | 1 | [RS Egypt reference](https://eg.rsdelivers.com/product/skf/61907/skf-61907-1-row-ball-bearing-35-mm-id-55-mm-od/2077047). 35 × 55 × 10 |
| 61810 / 6810 | 2 | [RS Egypt reference](https://eg.rsdelivers.com/product/skf/61810-2rs1/skf-61810-2rs1-1-row-ball-bearing-50-mm-id-65-mm-od/2076972). 50 × 65 × 7. Check actual shoulders against seals |
| External circlip | 1 | [DIN 471 dimensional reference](https://www.westfieldfasteners.co.uk/Standards/Clip-CircExt.html). Nominal shaft 35, thickness 1.50, groove Ø33 × 1.60. Check installed lug sweep within Ø45. Use expanding pliers |
| Steel pins Ø8 | 3 × 30 mm and 4 × 60 mm | [Egypt enquiry](https://eg.enrgtechglobal.com/category/mechanical-fluid-power-tools/fasteners-fixings/pins-keys-retaining-clips/dowel-pins?view-type=grid). International references for [30 mm h8](https://eshop.wuerth.de/Cylindrical-pin-ISO-2338-steel-plain-h8-PIN-CYL-UNHDND-ISO2338-H8-8X30/50942830.sku/en/US/EUR/) and [60 mm size](https://www.britishmetrics.com/details/product/hardened-pin-din-6325-iso-2338/hardened-dowel-pin-m8-x-60/bn857-8x60). Nominal size alone is insufficient. Require a smooth full land, measured slip fit through both actual inner rings without perceptible rocking, sufficient strength and a short end chamfer. Many hardened pins have positive m6 tolerance and will not slip. Reject those. Target overall length within ±0.15 mm and check stopping faces |
| Rigid motor flange | 1 | [Overseas dimensional example](https://probots.co.in/8mm-rigid-metal-flange-coupler.html). Ø8 through, Ø16 × 10 boss, Ø32 × 3 flange, four Ø4 plain holes on Ø24, flush set screws. Verify using gauge 03. Reject tapped-only or wrong-pitch versions |
| Socket screws and nuts | See list | [Egypt Bolt](https://egyptbolt.com/products.html?category=bolts). Standard DIN 912 heads, DIN 934 nuts. Check actual nut heights and grip. No metal washers added to internal stacks |

The exact pin fits, hub, clip and all screw lengths have **not** been confirmed on shelves in Egypt. A catalogue entry is not a complete local supply check. Motor, frame and arm mounting screws are selected for actual external thicknesses. The gearbox BOM excludes these, a joint support, a brake and a guard.

## If the hub is unavailable

D-input/D_drive.stl replaces A_sun plus the metal hub and all four M3 pairs. Add one M5 × 12 cap screw and M5 nut. Use only for a matching Ø8 D shaft with flat 3.5 mm from centre at Z13. Test D_gauge first. Slide the nut up from the rear, thread from the side toward the flat and put the bottom of the boss 7.5 mm from the motor face. Confirm the end of the shaft stays short of Z24. The optional STEP is oriented for printing. The main viewer and BOM show the metal hub. The printed interface has higher wear and slip risk during reversals and is intended for fit and unloaded work.
