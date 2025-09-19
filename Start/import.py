from Start.base_person import BasePerson
from Start.classWar import Warrior

egor = BasePerson("Egor", 22, 233, 333)
egor.descriptin_person()

egor_warior = Warrior("EgorWar", 23,32,32)
egor_warior.descriptin_person()
egor_warior.update_rage(1234)
egor_warior.descriptin_person()