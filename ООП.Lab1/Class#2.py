import doctest

class Benzine:
    def __init__(self, fuel: str, fuel_level: float):
        """
        Инициализация топлива.
        :param fuel: Октановое число топлива (АИ-'').
        :param fuel_level: Уровень топлива, в литрах.
        """
        self.fuel = fuel
        self.fuel_level = fuel_level

    def use(self, amount: float):
        """
        Использование топлива.
        :param amount:  Количество литров топлива.
        """
        if amount > self.fuel_level:
            raise ValueError('Недостаточно топлива.')
        self.fuel_level -= amount

    def refueling(self):
        """
        Заправка топлива.
        """
        self.fuel_level = 100.0
        print("Топливо полностью заправлено")

class Refueling:
    def __init__(self, benzine: Benzine, engine_size: float, consumption: float = 0.1):
        """
        Инициализация топливного бака.

        :param benzine: Объект Benzine, представляющий топливо.
        :param engine_size: Объем двигателя, в литрах.
        :param consumption: Расход топлива.
        """

        self.benzine = benzine
        self.engine_size = engine_size
        self.consumption = consumption

    def drive(self, distance: int):
        """
        Симулирует процесс езды и потребление топлива.
        :param distance: Расстояние.
        """

        benzine_usage = distance * self.engine_size * self.consumption
        self.benzine.use(benzine_usage)
        print(distance)


class Auto:
    def __init__(self,brand: str, model: str, refueling: Refueling):
        """
        Инициализация авто.

        :param brand: Марка авто.
        :param model: Модель авто.
        :param refueling: Объект Refuel, представляющий топливный бак.
        """
        self.brand = brand
        self.model = model
        self.refueling = refueling

    def drive(self, distance: int):
        """
        Симулирует процесс езды на автомобиле.
        :param distance: Расстояние в километрах
        """
        self.refueling.drive(distance)

    def gas_station(self, new_refueling: Refueling):
        """
        Заправка полного бака

        :param new_refueling: Объект заправка
        """
        self.refueling = new_refueling


if __name__ == "__main__":

    benzine_98 = Benzine(fuel = "98", fuel_level = 100.0)

    refueling = Refueling(benzine = benzine_98, engine_size = 5.0)

    my_auto = Auto(brand = "BMW", model="X5", refueling = refueling)

    # Едем на авто
    print(f"Запас топлива {my_auto.refueling.benzine.fuel_level}")
    print('Пройдено, км:'), my_auto.drive(50)
    print(f"Оставшийся запас топлива {my_auto.refueling.benzine.fuel_level}")

    # Заправляем авто
    my_auto.refueling.benzine.refueling()
    print(f"Запас топлива {my_auto.refueling.benzine.fuel_level}")
    print('Пройдено, км:'), my_auto.drive(200)
    print(f"Запас топлива {my_auto.refueling.benzine.fuel_level}")