class Person2():
    """Новый человек"""
    def __init__(self, name, age, height, weight = "Не был введен вес"):
        """Инициализация"""
        self.name = name
        self.age = age
        self.height = height
        self.weight = weight

    def descriptin_person(self):
        """Описание"""
        description = f"{self.name}, лет: {self.age}, рост: {self.height}, вес: {self.weight}"
        print(description)

    def get_weight(self):
        "Получение веса"
        print(f"вес {self.name}: {self.weight} ")    

    
    def update_weight(self, kg):
        "Изменение веса"
        self.weight = kg


# oleg = Person2("Oleg", 43, 55)
# oleg.descriptin_person()   
# oleg.get_weight()     

# oleg2 = Person2("Oleg2", 3, 5, 32)
# oleg2.get_weight()    
# oleg2.update_weight(200)
# oleg2.get_weight()


# Orc_Oleg = Warrior('Orc_Oleg', 222, 323, 323) 
# Orc_Oleg.descriptin_person()
# Orc_Oleg.get_rage()
# Orc_Oleg.update_rage(3434)
# Orc_Oleg.descriptin_person()