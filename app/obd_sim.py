import time
import random

class OBDReader:
    def __init__(self):
        self.rpm = 0
        self.speed = 0

    def read_loop(self):
        while True:
            self.rpm = random.randint(800, 3500)
            self.speed = random.randint(0, 120)
            time.sleep(0.3)

obd_reader = OBDReader()
