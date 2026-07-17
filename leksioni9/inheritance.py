#Python Inheritance (Trashëgimia)
"""
Trashëgimia (Inheritance) na lejon të krijojmë
një klasë që merr metodat dhe atributet e një klase tjetër.
Kjo ndihmon në ripërdorimin e kodit dhe në organizimin 
më të mirë të programit.

"""

#Parent class: quhet klasa bazë nga e cila trashëgojmë.
#Child class: quhet klasa që trashëgon nga një klasë tjetër.
class Mjet:
    def __init__(self, marka, modeli, ngjyra):
        self.marka = marka
        self.modeli = modeli
        self.ngjyra = ngjyra

    def printo_mjetin(self):
        print(f"{self.marka} | {self.modeli} | {self.ngjyra}")

m1 = Mjet("Benz", "c-class", "E zeze") 
m1.printo_mjetin()      

class Makina(Mjet):
    def __init__(self, marka, modeli, ngjyra, tapiceria, dyer):
        super().__init__(marka, modeli, ngjyra)
        self.tapiceria = tapiceria
        self.dyer = dyer

    def printo_mjetin(self):
        print(f"{self.marka} | {self.modeli} | {self.ngjyra} | Tapiceria {self.tapiceria} | {self.dyer} dyer")

audi = Makina("Audi", "A3", "E kuqe", "E zezë", 5)
audi.printo_mjetin()

class Motorr(Mjet):
    def __init__(self, marka, modeli, ngjyra, ka_kembeze, ka_kuti_helmete):
        super().__init__(marka, modeli, ngjyra)
        self.ka_kembeze = ka_kembeze
        self.ka_kuti_helmete = ka_kuti_helmete

    def printo_mjetin(self):
        super().printo_mjetin()
        print(f"{self.ka_kembeze} | {self.ka_kuti_helmete}")
    
moto = Motorr("Yamaha", "R7", "Blue", "Ka Kembeze", "Ka Helmete")
moto.printo_mjetin()





class Bankomat:
    def __init__(self, balance, card_number, pin):
        self.__balance = balance
        self.__card_number = card_number
        self.__pin = pin

    def set_balance(self, new_balance):
        print("Duke kryer veprimin...")
        self.__balance = new_balance

    def get_balance(self):
        return self.__balance


    
        

b1 = Bankomat(2000, "1234-5678-9111", 545)
b1.set_balance(5000)
print(b1.get_balance())



"""
class Character:
    def __init__(self, name:str, life:int): 
        self.name = name
        self.life = life

    def character_power(self):
        print(f"{self.name} has this superpower.")


class Hero(Character):
    def __init__(self, name, life, power ):
        super().__init__(name, life)
        self.power = power

    def character_power(self):
        print(f"{self.name} {self.power}")

batman = Hero("Batman", 100)
batman.character_power()


class Enemy(Character):
    def __init__(self, name, life, power):
        super().__init__(name, life)
        self.power = power
    
    def character_power(self):
        print(f"{self.name} {self.power}")
"""

        


#Krijimi i një Parent Class

#Krijimi i Child Class

#Hero Class

#Shtimi i __init__() në Child Class


