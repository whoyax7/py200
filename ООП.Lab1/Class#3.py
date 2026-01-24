import doctest
from typing import Union

class Watch:
    def __init__ (self, hours: Union[int], minutes: Union[int]):
        """
        Инициализируем объект часы.
        :param hours: Обозначает часы.
        :param minutes: Обозначает минуты.
        Пример:
        >>> watch = Watch(15, 30) # Экземпляр класса
        """

        self.hours = None
        self.init_hours(hours)

        self.minutes = None
        self.init_minutes(minutes)

    def init_hours(self,hours):
        """
        Инициализируем часы на текущий момент.
        :param hours: Часы.
        """
        if not isinstance(hours, int):
            raise TypeError('Введите целое число')
        if hours < 0 or hours > 24:
            raise ValueError('Введите число от 0 до 24')
        self.hours = hours

    def init_minutes(self, minutes):
        """
        Инициализируем минуты на текущий момент.
        :param minutes: Минуты.
        """
        if not isinstance(minutes, int):
            raise TypeError('Введите целое число')
        if minutes < 0 or minutes > 60:
            raise ValueError('Введите число от 0 до 60')
        self.minutes = minutes


    def alarm(self, alarm_hours: int, alarm_minutes: int):
        """
       Функция показывает сколько времени осталось до сигнала будильника.
       :param alarm_hours Часы сигнала.
       :param alarm_minutes Минуты сигнала.
       :return: Сколько с текущего времени часов и минут пройдет до сигнала будильника

       Пример:
       >>> watch = Watch(22, 00)
       >>> watch.alarm(8, 00)
       (10, 0)
       """
        if not isinstance(alarm_hours, int):
            raise TypeError('Введите целое число')
        if alarm_hours < 0 or alarm_hours > 24:
            raise ValueError('Введите число от 0 до 24')
        self.alarm_hours = alarm_hours

        if not isinstance(alarm_minutes, int):
            raise TypeError('Введите целое число')
        if alarm_minutes < 0 or alarm_minutes > 60:
            raise ValueError('Введите число от 0 до 60')
        self.alarm_minutes = alarm_minutes

        total_minutes = 0

        while not (self.hours == alarm_hours and self.minutes == alarm_minutes):
            total_minutes += 1
            self.minutes += 1

            if self.minutes == 60:
                self.minutes = 0
                self.hours += 1

            if self.hours == 24:
                self.hours = 0

        diff_hours = total_minutes // 60
        diff_minutes = total_minutes % 60

        return diff_hours,diff_minutes

if __name__ == "__main__":
    doctest.testmod()

if __name__ == "__main__":
    watch = Watch(22,00)
    diff_hours, diff_minutes = watch.alarm(23, 59)
    print(f'До сигнала осталось: {diff_hours} ч. {diff_minutes} м.')



