# Инструкции к заданию:
# Создайте класс Car. Добавьте обязательные атрибуты класса: модель, год выпуска, объем двигателя, цена, пробег, количество колес = 4.
# Содайте 1 экземпляр класса
# Создать класс наследник - Грузовик. Который, наследует все атрибуты класса, но количество колес = 8.
# Создать 1 экземпляр класса Наследника
# Добавить метод, который возвращает информацию по объекту (как в учебном видео метод description)

class Car():
    """Создаем автомобиль"""

    def __init__(self, model, year_of_manufacture, engine_capacity, price, mileage):
        """Атрибуты"""
        self.model = model
        self.year_of_manufacture = year_of_manufacture
        self.engine_capacity = engine_capacity
        self.price = price
        self.mileage = mileage
        self.number_of_wheels = 4

    def description(self):    
        description = f"Модель авто: {self.model},\n Год выпуска: {self.year_of_manufacture},\n Обьем двигателя: {self.engine_capacity} л,\n Цена: {self.price} денег,\n Пробег: {self.mileage} км,\n Количество колес: {self.number_of_wheels}"
        print(description)


lada_6455 = Car("Lada: 6435", 1996, 1.2, 4000000, 100)
lada_6455.description()


class Truck(Car):
    """Создаем грузовик"""
    def __init__(self, model, year_of_manufacture, engine_capacity, price, mileage):
        super().__init__(model, year_of_manufacture, engine_capacity, price, mileage)   
        self.number_of_wheels = 8


kamaz = Truck("Камаз", 2025, 12, 25000000, 1200)    
kamaz.description()    