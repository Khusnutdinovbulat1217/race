class Track:
    def __init__(self, length, cars):
        self._length = length
        self._cars = cars

    def ride(self):
        print("Ride")
        print("Участники:")
        for car in self._cars:
            print(car.get_name())

        result_tab = sorted(
            self._cars,
            key=lambda car: self._length / car.get_speed() if car.get_speed() else float("inf"),
        )
        print("Результаты:")
        for i, car in enumerate(result_tab, start=1):
            print(f"{i} место: {car.get_name()}")