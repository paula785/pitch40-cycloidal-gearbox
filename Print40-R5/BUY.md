# Materials and buying guide

**Buy finished stock only.** [Stock quantities](stock.csv) cover the standard M4 hub configuration. Never grind a pin, drill a hub, shorten a bolt, machine a shoulder or cut a keyway for R5. Reject incompatible parts or revise the printed interface and repeat the tests.

### Filament

The proposed first trial uses **Polymaker Fiberon PA612-CF15** for all bespoke parts. Its lower moisture sensitivity than PA6-based nylon, available directional coupon data and stiffness make it a reasonable starting point. Long-term sliding wear against another carbon-filled gear remains unproven. Inspect for dust and rising drag. A lubricant needs compatibility with the actual resin, bearings and seals.

[Material data sheet](https://fiberon.polymaker.com/wp-content/uploads/TDS_FIBERON-PA612-CF15_V1.1_EN.pdf) · [Egypt-facing filament listing](https://www.desertcart.com.eg/products/659876418-polymaker-fiberon-pa612-cf15-carbon-fiber-nylon-filament-1-75mm) · [Cairo engineering filament supplier](https://3dexpresscairo.com/product-category/filament/engineering-filament/)

The CAD plastic estimate is 1.74 kg at 1.03 g/cm³ before trials and rejects. Budget by actual slicer usage. A 2 kg purchase leaves little allowance for the large gauges and setup waste. Requalify the geometry if substituting another material.

### Procurement checks in Egypt

Stock changes. The links establish commercial sizes or suppliers to ask. The complete list has not been confirmed on shelves in Egypt. The two pin references below are international catalogue items.

| Item | Qty | What to ask for |
|---|---:|---|
| [608](https://electrolik-eg.com/product/ball-bearings-608/) or [Nabda](https://nabda-eg.com/shop/motors-mechanics-belts-pulleys-bearings-137/ball-bearing-608-4022) | 16 | 8 × 22 × 7. Two per planet plus two sun pilots. Check inner race faces against raised printed lands |
| [61907 / 6907](https://eg.rsdelivers.com/product/skf/61907/skf-61907-1-row-ball-bearing-35-mm-id-55-mm-od/2077047) | 1 | 35 × 55 × 10. Stage A support |
| [61810 / 6810](https://eg.rsdelivers.com/product/skf/61810-2rs1/skf-61810-2rs1-1-row-ball-bearing-50-mm-id-65-mm-od/2076972) | 2 | 50 × 65 × 7. Matched output pair. Check seal clearances |
| [TR 8 × 40](https://www.trfastenings.com/Products/Catalogue/pins-and-keys/Pins/Parallel-Dowel/ISO2338-h8-Tolerance/TR00034052-000) | 3 | ISO 2338 steel parallel pins, h8 enquiry, stage A |
| [TR 8 × 70](https://www.trfastenings.com/products/Catalogue/Pins-and-keys/Pins/Parallel-Dowel/ISO2338-h8-Tolerance/TR00034060-000) | 4 | Same family, stage B. [Local enquiry](https://eg.enrgtechglobal.com/category/mechanical-fluid-power-tools/fasteners-fixings/pins-keys-retaining-clips/dowel-pins?view-type=grid) |
| [Commercial flange example](https://probots.co.in/8mm-rigid-metal-flange-coupler.html) | 1 | Ø8 bore, Ø16 × 10 boss, Ø32 × 3 flange, four Ø4 plain holes on Ø24, flush set screws. Overseas reference. Test actual hole fit |
| [Fastener supplier](https://egyptbolt.com/products.html?category=bolts) | Per CSV | Metric socket cap DIN 912 and DIN 934 nuts. Check the actual under-head length, nut height and head diameter against recesses |

**Measure before accepting.** Require straight, smooth pins with short chamfers and a controlled slip fit through both real 608 inner races. Nominal h8 alone cannot guarantee that fit. Reject interference and rocking. Target overall length within 0.15 mm of nominal, with both ends engaged, and obtain a strength specification. The nominal 0.40 mm total end float can disappear with print shrinkage.

**Two input options.** Use the M4 route only if the actual four through holes freely pass the four M4 screws. The referenced supplier describes M3 hardware for its nominal Ø4 holes. For that case, replace A_sun with selection/A_sun_M3.stl, replace four M4 × 10 screws and four M4 nuts with four M3 × 10 and four M3 nuts. Seven M4 cage nuts remain. Use the alignment jig in either case. The alternative has more clearance around the screws and depends on clamp friction. Any slip requires a stop. The main STEP, viewer and mass list show the M4 configuration.

Motor, arm and frame screws depend on external thickness. Use standard lengths and, where suitable, washers outside the reducer. Do not add washers within the dimensioned stack. Gauges, supports, guards and test equipment are separate.
