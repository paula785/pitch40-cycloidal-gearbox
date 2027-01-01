"""J1 only. Portable integer logic. Units are AS5600 counts and DM542 pulses."""
CPR = 4096
PPR = 200 * 8 * 40

def delta(a, b):
    return (a - b + 2048) % CPR - 2048

def raw(bus):
    # Separate reads. Only the angle register pair relies on auto-increment.
    status = bus.readfrom_mem(0x36, 0x0B, 1)[0]
    if status & 0x38 != 0x20:
        raise ValueError('magnet status 0x%02x' % status)
    hi, lo = bus.readfrom_mem(0x36, 0x0C, 2)
    return ((hi & 15) << 8) | lo

def follow_error(pulses_from_datum, measured_counts):
    # Signed error in degrees. Deliberately no wrap of the command.
    return 360 * (pulses_from_datum / PPR - measured_counts / CPR)

class Tracker:
    def __init__(self, zero, sign):
        if sign not in (-1, 1) or not 0 <= zero < CPR:
            raise ValueError('calibration')
        self.zero, self.sign = zero, sign
        self.last = None
        self.failed = False

    def sample(self, bus, elapsed_ms):
        if self.failed:
            raise RuntimeError('latched')
        self.failed = True
        a = raw(bus)
        if self.last is None:
            self.pos = self.sign * delta(a, self.zero)
        else:
            d = self.sign * delta(a, self.last)
            # Allow 60 deg/s plus four counts of reading and timing uncertainty.
            if not 0 <= elapsed_ms <= 80 or abs(d) > 4 + 0.683 * elapsed_ms:
                raise ValueError('time gap or implausible jump')
            self.pos += d
        self.last = a
        self.failed = False
        return self.pos

class Trim:
    """One small supervised bench move. Never clear faults in the same session."""
    def __init__(self, target):
        if type(target) is not int or abs(target) > 12:
            raise ValueError('target outside bench window')
        self.target = target
        self.used = self.stable = 0
        self.direction = 0
        self.active = True

    def next(self, pos, held, age_ms):
        if not self.active:
            raise RuntimeError('inactive')
        self.active = False
        error = self.target - pos
        if not held or not 0 <= age_ms < 4000 or abs(pos) > 18 or abs(error) > 14:
            raise ValueError('interlock, timeout or travel')
        if not self.direction and abs(pos) > 2:
            raise ValueError('start at fixture datum')
        if abs(error) <= 2:
            self.stable += 1
            self.active = self.stable < 5
            return 0
        self.stable = 0
        direction = 1 if error > 0 else -1
        if self.direction and self.direction != direction:
            raise ValueError('overshoot')
        if self.direction * pos < -2:
            raise ValueError('wrong direction')
        if self.used >= 320:
            raise ValueError('pulse budget')
        self.direction = direction
        self.used += 8
        self.active = True
        return direction * 8
