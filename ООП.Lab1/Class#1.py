import doctest

class Parking:
    def __init__(self, total_spaces: int, occupied_spaces: int):
        """

        :param total_spaces: общее количество парковочных мест
        :param occupied_spaces: количество занятых мест

        Пример:
        >>> parking = Parking(100, 50) # инициализация экземпляра класса
        """
        if not isinstance(total_spaces, int):
            raise TypeError('Значение должно быть int')
        if total_spaces <= 0:
            raise ValueError('Количество мест должно быть больше 0')
        self.total_spaces = total_spaces

        if not isinstance(occupied_spaces, int):
            raise TypeError('Значение должно быть int')
        if occupied_spaces > total_spaces:
            raise ValueError('Количество занятых мест не должно превышать общего количества')
        if occupied_spaces < 0:
            raise ValueError('Количество занятых мест не может быть отрицательным')
        self.occupied_spaces = occupied_spaces

    def free_parking_spaces(self) -> bool:
        """
        Функция проверяет есть ли свободные парковочные места

        :return: Есть ли парковочные места

        Пример:
        >>> parking = Parking(100, 50)
        >>> parking.free_parking_spaces()
        True
        """
        if self.occupied_spaces < self.total_spaces:
            return True
        return False

    def add_car_to_parking(self, car: int):
        """
        Функция увеличивает счетчик занятых парковочных мест

        :param car: Количество машин, занявших места на парковке

        Примеры:
        >>> parking = Parking(500, 0)
        >>> parking.add_car_to_parking(200)
        >>> parking.occupied_spaces
        200
        """
        if not isinstance(car, (int, float)):
            raise TypeError("Количество добавляемых авто должно быть типа int или float")
        if car < 0:
            raise ValueError("Количество добавляемых авто должно быть положительным числом")
        if self.occupied_spaces + car > self.total_spaces:
            raise ValueError("Парковка переполнена")
        self.occupied_spaces += car


    def remove_car_from_parking(self, car: int):
        """
        Функция уменьшает счетчик занятых парковочных мест

        :param car: Количество машин, уехавших с парковки

        Примеры:
        >>> parking = Parking(500, 300)
        >>> parking.remove_car_from_parking(100)
        >>> parking.occupied_spaces
        200
        """
        if not isinstance(car, (int, float)):
            raise TypeError("Количество уезжающих авто должно быть типа int или float")
        if car < 0:
            raise ValueError("Количество уезжающих авто должно быть положительным числом")
        if car > self.occupied_spaces:
            raise ValueError("Уезжающих машин больше, чем общее количество машин")
        self.occupied_spaces -= car


if __name__ == "__main__":
    doctest.testmod()
