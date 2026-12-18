from Track import Track
from CarFabric import CarFabrick

if __name__ == "__main__":
    car_fabric = CarFabrick()
    car_fabric.create_cars()
    length = int(input("Введите длину трассы: "))
    track = Track(length, car_fabric.get_cars())
    track.ride()