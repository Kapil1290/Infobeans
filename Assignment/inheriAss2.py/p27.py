from abc import ABC, abstractmethod

class Character(ABC):
    @abstractmethod
    def attack(self):
        pass
class Archer(Character):
    def attack(self):
        print("Attack via archs")
class Warrior(Character):
    def attack(self):
        print("Attack via sword")
class Mage(Character):
    def attack(self):
        print("Attack via magi")

c = Archer()
c.attack()