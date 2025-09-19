from Start.classPerson2 import Person2

class Warrior(Person2):
    """Add warrior"""

    def __init__(self, name, age, height, weight="Не был введен вес"):
        super().__init__(name, age, height, weight)
        self.rage = 100

    def get_rage(self):
        "Получение ярости"
        print(f"ярость {self.name}: {self.rage} ")    

    def update_rage(self, rage):
        "Изменение ярости"
        self.rage = rage


    def descriptin_person(self):
        """Описание"""
        description = f"{self.name}, лет: {self.age}, рост: {self.height}, вес: {self.weight}, ярость {self.rage}"
        print(description)


     