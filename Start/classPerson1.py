class Person():
    """"Человек"""

    def __init__(self, name, age):
        """Атрибуты"""
        self.name = name
        self.age = age
        print('Человек готов')        
        
    def sing(self):
        '''Песня'''
        print(self.name + ' говорит aaaaaaaaa')    

    def danse(self):
        print(self.name + ' странно дрыгается')    



oleg = Person("Oleg", 34)
egor = Person("Egor", 354)


oleg.sing()
egor.danse()