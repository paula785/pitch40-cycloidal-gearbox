# J1 output feedback · AS5600 + ESP32

The magnet turns directly with the Ø15 shaft after the flexible coupling. The PCB stays fixed to the outboard bearing block. No extra gear or multiplexer is needed for one sensor. This measures shaft rotation. A slipping link beyond the arm clamp or a loose magnet can make the angle misleading. Fit witness marks and use a separate mechanical reference.

## Mechanical setup

1. Print the shaft and magnet gauges. Verify the **diametrically magnetized** Ø4 × 2 disc with the actual IC before bonding. An axially magnetized disc is unsuitable. The field depends on grade, alignment and nearby steel. Test through a full turn with the actual shaft present. Change the printed pocket and revalidate if the magnet fails the field test.
2. Use an adhesive compatible with conditioned nylon, steel and the magnet coating. Use a jig to centre E_rotor on the last 10 mm of shaft and seat the shaft against the internal stop. The Ø4.16 pocket opens through the end wall. Fixture the magnet **flush** at the outer face, fill and bond from behind before bonding the cup to the shaft. Leave the shaft seat clean. The 5 mm nominal space behind the magnet separates it from the steel. Check retention, eccentricity and face runout after curing. Contain loose parts with a guard.
3. Four 37.8 posts and four 0.8 shims sit between the far bearing cover and E_tray. Position the tray on the M4 × 65 ties. Secure the chip side of the board facing the shaft, chip centred through the aperture, with insulating adhesive at clear peripheral lands. Avoid exposed pads against carbon-filled plastic. Route the cable outward and tie it at the two holes. Check the cable cannot enter the moving envelope.
4. Nominal magnet face Z452, tray underside Z452.6, PCB underside Z454.8 and chip face Z453.3 give **1.3 mm sensor air gap** and **0.6 mm cup-to-tray clearance**. Measure both across a full revolution and at both limits of end float. Match all four shims. Changing thickness by +0.2 adds +0.2 to both gaps. Reject any build where tolerances, vibration, temperature or thrust could close either gap. If uncertain increase clearance and repeat field testing. The [ams AS5600 datasheet](https://download.mikroe.com/documents/datasheets/AS5600%20Datasheet.pdf) gives a typical 0.5–3 mm range depending on the magnet. Seek midrange AGC at the actual supply with reliable status over the full operating arc. Check with motor current on and off.

## Wiring

Use a classic ESP32 and a verified 3.3 V AS5600 breakout. Check the board schematic for regulator, DIR strap and pull-ups. Power down before wiring.

| ESP32 | Connection |
|---|---|
| 3V3, GND | Compatible sensor supply, common signal return |
| GPIO21, GPIO22 | SDA and SCL at 100 kHz, both pulled up to 3.3 V only. Check on-board pull-ups first |
| GPIO27 | Optional momentary hold switch to 3V3 with external pull-down to ground |
| GPIO25, GPIO26 | Optional STEP, DIR into a compatible isolated line interface only. Use hardware inactive levels at boot |

Use short sensor wiring away from motor conductors. Secure DIR on the sensor according to its board diagram. Never connect 24 V to the ESP32 or sensor. Check actual DM542 variant, input current, polarity, isolation, setup times and current settings. Use a suitable buffered interface. Do not directly drive the optocouplers from GPIO. No ENA or brake control is provided. Keep a hardware inhibit and independent stop. Use one pulse source only.

## Commissioning on MicroPython

Copy j1.py and esp32_j1.py to the board. There is no boot script. Begin with motor power isolated, arm disconnected and external motion disabled.

    import esp32_j1 as axis
    axis.monitor()

Use Ctrl-C to exit. The first run prints RAW angle and AGC. Register 0x0B must indicate MD set, ML and MH clear. Joint readings use the raw 0x0C/0x0D pair at 7-bit 0x36. No OTP writes. Check slow turns in both directions and stable readings near count rollover. At a mechanical datum record ZERO. Manually move a few degrees in the positive direction and determine SIGN from the shortest count delta. Set both in esp32_j1.py or in RAM, e.g. axis.ZERO = your_measured_integer and axis.SIGN = 1 if counts increase. Re-run monitor. After power-up the initial position resolves only within half a turn of the datum. Re-reference when ambiguous.

4096 counts per turn gives 0.08789° per count, about 0.84 mm arc at 550 mm. Resolution is not absolute accuracy. Characterize offset, scale, eccentricity and repeatability against an independent angle reference under reversal. One full motor step through 40:1 gives 0.045° output. A single missed step cannot be resolved reliably.

For another controller pass the synchronized signed STEP total since the same datum and the unwrapped shaft count to j1.follow_error(). For a 200-step motor at 1/8 microstepping and 40:1 the comparison uses 64,000 pulses per turn. Log both signals with synchronized timestamps. Measure normal lag at different speeds before setting any following-error threshold. A large residual can be slip, flex, backlash, timing error or lost steps. The monitor alone does not acquire external STEP pulses.

## Optional closed-loop bench trim

Only for a guarded, **unloaded** test rig with travel limits, a separate hardware stop and a verified direction. This demonstration is a low speed position loop, unsuitable for carrying or holding the arm. First verify driver direction independently and confirm an inactive STEP output during reset. Remove other pulse generators. Explicitly set axis.POS_LEVEL to the verified positive DIR level and axis.ALLOW_TRIM to True in RAM. Start within two counts of the fixture datum. Call axis.bench(8) for a target of +8 counts from that datum. Release the switch first and press it on the prompt. Releasing the switch ends the attempt on the next software check. Verify with motor power isolated before a powered test.

The routine rereads the sensor after each group of eight pulses, moves toward the target, and requests five samples within two counts. Maximum target ±12 counts, measured window ±18, 320 pulse total or 4 s. No reversal or repeated automatic retries. Bad status, timing gaps, implausible jumps, switch release, direction faults or exhausted budget abort the call. Isolate and investigate, then re-reference before a new call. A plausible stuck reading can consume the full pulse budget. Even successful convergence cannot prove the sensor is functional. These software checks are not safety functions. The routine does not implement the 5 rpm trajectory, a safety stop or a holding brake.

Run python control/test_j1.py for host tests. They simulate digital data and motion, excluding I2C electrical characteristics, real-time behaviour, elastic loads, magnetic interference and driver hardware.
