#CarComponent.py
class CarComponent(): # это мы сделали компоненты
    _name: str

    def get_name(self):
        return self._name

class Engine(CarComponent): #тут мы ссылаемся на класс, что выше
    def __init__(self, name, power):
        self._name = name
        self._power = power

def get_power(self):
    return self._power # это доступ к приватному power (self._power = power)

             