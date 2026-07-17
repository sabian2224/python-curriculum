""" 
Ushtrimi 1: Krijo një klasë Animal me atributet:
name, age
Dhe një metodë:
make_sound() që printon "Animal makes a sound"
Pastaj krijo një child class Dog që trashëgon nga Animal.
--Detyra:
krijo një objekt Dog
printo name
thirr metodën make_sound()

"""


"""
Ushtrimi 2: Krijo një klasë Vehicle me atribute:
-->brand, year
Pastaj krijo child class Car që shton edhe:
-->doors

Detyra:
përdor super().__init__()
krijo një objekt Car
printo të gjitha atributet
"""

"""
5. Child class me constructor të vetin

Krijo parent class `Employee` me:
* name
* salary

Krijo child class `Manager` me:

* `department`
Detyra:
* inicializo atributet e parent class me `super()`
* shto një metodë `show_details()` që shfaq gjithçka
---
"""

"""
class Employee():
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

class Manager(Employee):
    def __init__(self, name, salary, department):        
        super().__init__(name, salary)
        self.department = department

    def show_details(self):
        print(f"{self.name} {self.salary} {self.department}")

m1 = Manager("Sabian", 5000, "SEO")
m1.show_details()
"""


"""
---Employee Management System me Inheritance---

Krijo një parent class `Employee` me atributet:

* `name`
* `salary`

Dhe me metodat:

* `show_details()` → të shfaqë emrin dhe pagën
* `work()` → të printojë `"Employee is working"`
* `annual_salary()` → të kthejë pagën vjetore
"""


"""
Krijo child class Manager
Atribut shtesë:
--> department

Kërkesat:
* përdor super().__init__()
* bëj override metodën show_details() që të shfaqë edhe department
* bëj override metodën work()
* krijo një metodë të re manage_team()
* bëj override metodën annual_salary() duke i shtuar bonus 20%
---
"""


"""
### Krijo child class `Developer`

Duhet të trashëgojë nga `Employee`.

Atribut shtesë:
* `programming_language`

Kërkesat:

* përdor `super().__init__()`
* bëj override metodën `show_details()` që të shfaqë edhe `programming_language`
* bëj override metodën `work()`
* krijo një metodë të re `write_code()`
* bëj override metodën `annual_salary()` duke i shtuar bonus 10%

---"""

"""
## Detyrat
1. Krijo nga një objekt për secilën klasë:

* një `Manager`
* një `Developer`

2. Për secilin objekt:

* thirr `show_details()`
* thirr `work()`
* thirr metodën e veçantë të klasës së tij
* printo `annual_salary()`

3. Krijo një listë me të gjithë punonjësit.

4. Bëj loop në listë dhe për secilin:
* thirr `show_details()`
* thirr `work()`
* printo pagën vjetore

5. Përdor `isinstance()` për të kontrolluar disa raste, p.sh.:
* a është `Manager` një `Employee`
* a është `Developer` një `Employee`
* a është `Designer` një `Manager`

"""