from abc import ABC, abstractmethod
import logging

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)


class Vehicle(ABC):

    def __init__(self, make: str, model: str):
        self.make = make
        self.model = model

    @abstractmethod
    def start_engine(self) -> None:
        pass


class Car(Vehicle):

    def __init__(self, make: str, model: str, region: str):
        super().__init__(make, model)
        self.region = region

    def start_engine(self) -> None:
        logging.info(f"{self.make} {self.model} ({self.region}): Двигун запущено")


class Motorcycle(Vehicle):

    def __init__(self, make: str, model: str, region: str):
        super().__init__(make, model)
        self.region = region

    def start_engine(self) -> None:
        logging.info(f"{self.make} {self.model} ({self.region}): Двигун запущено")


# ----


class VehicleFactory(ABC):

    @abstractmethod
    def create_car(self, make: str, model: str) -> Car:
        return

    @abstractmethod
    def create_motorcycle(self, make: str, model: str) -> Motorcycle:
        pass


class USVehicleFactory(VehicleFactory):

    def create_car(self, make: str, model: str) -> Car:
        return Car(make, model, "US Spec")

    def create_motorcycle(self, make: str, model: str) -> Motorcycle:
        return Motorcycle(make, model, "US Spec")


class EUVehicleFactory(VehicleFactory):

    def create_car(self, make: str, model: str) -> Car:
        return Car(make, model, "EU Spec")

    def create_motorcycle(self, make: str, model: str) -> Motorcycle:
        return Motorcycle(make, model, "EU Spec")


# ----

if __name__ == "__main__":
    us_factory = USVehicleFactory()
    en_factory = EUVehicleFactory()

    # US factory
    vehicle1 = us_factory.create_car("Cadillac", "CT5-V")
    vehicle1.start_engine()

    vehicle2 = us_factory.create_motorcycle("Harley-Davidson", "Sportster")
    vehicle2.start_engine()

    # EU factory
    vehicle3 = en_factory.create_car("Volkswagen", "T Roc")
    vehicle3.start_engine()
    vehicle4 = en_factory.create_motorcycle("Moto Guzzi", "California")
    vehicle4.start_engine()
