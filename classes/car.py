from .vehicle import Vehicle
from .engine import Engine

class Car(Vehicle):

    def __init__(self, license_plate, year):
        super().__init__(license_plate, year)
        self.engine = Engine
