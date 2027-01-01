"""Classic ESP32 MicroPython. Importing this module never configures motion pins."""
from machine import Pin, I2C
import time
from j1 import Tracker, Trim, raw

ALLOW_TRIM = False
ZERO = None      # read in the mechanical fixture, 0..4095
SIGN = None      # +1 or -1 from manual positive travel
POS_LEVEL = None # 0 or 1 from separate driver direction check

def sensor():
    return I2C(0, sda=Pin(21), scl=Pin(22), freq=100000, timeout=10000)

def monitor():
    bus = sensor()
    track = Tracker(ZERO, SIGN) if ZERO is not None else None
    last = time.ticks_ms()
    while True:
        now = time.ticks_ms()
        if track is None:
            a = raw(bus)
            print('raw', a, 'deg', a*360/4096, 'AGC', bus.readfrom_mem(0x36, 0x1A, 1)[0])
        else:
            pos = track.sample(bus, time.ticks_diff(now, last))
            print('raw', track.last, 'joint_deg', pos*360/4096)
        last = now
        time.sleep_ms(25)

def bench(target_counts):
    if not ALLOW_TRIM or ZERO is None or SIGN is None or POS_LEVEL not in (0,1):
        raise RuntimeError('disabled or uncalibrated')
    tr = Tracker(ZERO, SIGN)
    loop = Trim(target_counts)
    bus = sensor()
    hold = Pin(27, Pin.IN, Pin.PULL_DOWN)
    if hold.value():
        raise RuntimeError('release first')
    step = Pin(25, Pin.OUT, value=0)
    direction = Pin(26, Pin.OUT, value=0)
    try:
        print('Unloaded test only. Hold the bench switch within five seconds.')
        start = time.ticks_ms()
        while not hold.value():
            if time.ticks_diff(time.ticks_ms(), start) > 5000:
                raise RuntimeError('start expired')
            time.sleep_ms(5)
        start = last = time.ticks_ms()
        while loop.active:
            now = time.ticks_ms()
            pos = tr.sample(bus, time.ticks_diff(now, last))
            last = now
            def ok():
                return hold.value() and time.ticks_diff(time.ticks_ms(), last) < 50 and time.ticks_diff(time.ticks_ms(), start) < 4000
            n = loop.next(pos, ok(), time.ticks_diff(time.ticks_ms(), start))
            if n:
                direction.value(POS_LEVEL if n > 0 else 1-POS_LEVEL)
                time.sleep_us(100)
                for i in range(abs(n)):
                    if not ok():
                        raise RuntimeError('switch or deadline')
                    step.on()
                    time.sleep_us(40)
                    step.off()
                    time.sleep_ms(2)
            time.sleep_ms(12)
        return pos, loop.used
    finally:
        step.off()
