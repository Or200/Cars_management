from abc import ABC, abstractmethod

class Vehicle(ABC):
    
    def __init__(self, license_plate: int, year: int):
        self.__license_plate = license_plate
        self.__year = year

    def get_year(self) -> int:
        if self.__year:
            return self.__year
        
    def get_license_plate(self) -> int:
        if self.__license_plate:
            return self.__license_plate
        
    def set_year(self, year):
        if self.__year:
            self.__year = year
        
    def set_license_plate(self, license_plate):
        if self.__license_plate:
            self.__license_plate = license_plate
        
    @abstractmethod
    def calculate_annual_tax(self):
        pass

