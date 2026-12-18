from Car import Car
from CarComponent import Engine  # один импорт, откуда реально нужен

class CarFabrick:
    def __init__(self):
        self._cars = []
        self._engine_list = [
            Engine("KIA", 1.5),
            Engine("Форд", 1.8),
            Engine("BMW", 2.0),
        ]
        self._engine_dict = {
            index: value for index, value in enumerate(self._engine_list)
        }

    def _print_engine(self):
        for index, engine in self._engine_dict.items():
            print(index, engine.get_name(), engine.get_power())

    def _pick_engine(self):
        while True:
            try:
                index_engine = int(input("Введите номер выбранного мотора: "))
                return self._engine_dict[index_engine]
            except (ValueError, KeyError):
                print("Некорректный номер, попробуйте снова.")

    def create_car(self):
        self._print_engine()
        maker = input("Введите производителя машины (Форд, KIA, BMW): ")
        model = input("Введите модель машины: ")
        year = int(input("Введите год машины: "))
        car = Car(maker, model, year)
        car.add_components_to_car(engine=self._pick_engine())
        self._cars.append(car)
        return car

    def create_cars(self):
        while True:
            self.create_car()
            if input("Введите 'выход' для завершения: ").strip().lower() == "выход":
                break

    def get_cars(self):
        return list(self._cars)