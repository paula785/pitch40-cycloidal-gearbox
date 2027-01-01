import unittest
from j1 import *

class Bus:
    angle = 0
    status = 32
    def readfrom_mem(self, addr, reg, n):
        assert addr == 0x36
        if reg == 11 and n == 1:
            return bytes([self.status])
        assert reg == 12 and n == 2
        return self.angle.to_bytes(2, 'big')

class Tests(unittest.TestCase):
    def test_bad_field(self):
        b=Bus()
        for b.status in [0,8,16,40,48,56]:
            t=Tracker(0,1)
            with self.assertRaises(ValueError): t.sample(b,0)
            with self.assertRaises(RuntimeError): t.sample(b,1)
    def test_io(self):
        class Bad:
            def readfrom_mem(self,*args): raise OSError()
        t=Tracker(0,1)
        with self.assertRaises(OSError): t.sample(Bad(),1)
        with self.assertRaises(RuntimeError): t.sample(Bus(),1)
    def test_cross_zero(self):
        for sign in [-1,1]:
            t=Tracker(4094,sign)
            b=Bus()
            for b.angle in [4094,4095,0,1,0,4095]:
                self.assertEqual(t.sample(b,10),sign*delta(b.angle,4094))
    def test_full_turn(self):
        t=Tracker(0,1)
        b=Bus()
        for i in range(4097):
            b.angle=i%4096
            self.assertEqual(t.sample(b,10),i)
        self.assertEqual(follow_error(64000,i),0)
        self.assertEqual(follow_error(32000,0),180)
    def test_stale_jump(self):
        for age,angle in [(81,0),(10,80)]:
            t=Tracker(0,1)
            b=Bus()
            t.sample(b,0)
            b.angle=angle
            with self.assertRaises(ValueError): t.sample(b,age)
    def test_interlocks(self):
        for args in [(0,False,0),(0,True,4000),(19,True,1),(3,True,1)]:
            c=Trim(6)
            with self.assertRaises(ValueError): c.next(*args)
            with self.assertRaises(RuntimeError): c.next(0,True,0)
        with self.assertRaises(ValueError): Trim(13)
    def test_stuck_sensor(self):
        c=Trim(8)
        for i in range(40): self.assertEqual(c.next(0,True,i*30),8)
        with self.assertRaises(ValueError): c.next(0,True,1210)
        self.assertEqual(c.used,320)
    def test_wrong_way_overshoot(self):
        for pos in [-3,10]:
            c=Trim(6)
            c.next(0,True,0)
            with self.assertRaises(ValueError): c.next(pos,True,35)
    def test_converges(self):
        for target in range(-12,13):
            for lost in [0,75,130]:
                c=Trim(target)
                pulses=0
                for i in range(60):
                    pos=round(max(abs(pulses)-lost,0)*CPR/PPR)*(1 if pulses>0 else -1)
                    pulses+=c.next(pos,True,i*30)
                    if not c.active: break
                self.assertLessEqual(abs(target-pos),2)
                self.assertFalse(c.active)
                self.assertLessEqual(abs(pulses),320)

if __name__=='__main__': unittest.main(verbosity=2)
