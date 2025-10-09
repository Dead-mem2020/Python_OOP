class Person:
    
    def __init__(self, id, name, surname, age, gender):
        self.id = id
        self.name = name
        self.surname = surname
        self.age = age
        self.gender = gender

    
osoba = (1, "Petr", "Jánek", 20, "M")

# Dědičnost
# student a zaměstnanec budou mít stejné vlastnosti jako person
# student a zaměstnanec budou mít navíc alespoň 3 různé další vlastnosti

class Student(Person):

    def __init__(self, id, name, surname, age, gender, studclass, year, field):
        super().__init__(id, name, surname, age, gender)
        self.studclass = studclass
        self.year = year
        self.field = field

zak1 = Student(15, "Jan", "Novák", 19, "M", "IT3A", 2026, "IT")
    


class Employee(Person):

    def __init__(self, id, name, surname, age, gender, workplace, position, salary):
        super().__init__(id, name, surname, age, gender)
        self.workplace = workplace
        self.position = position
        self.salary = salary

zaměst1 = ("Makrelba s.r.o", "pokladní", 35000)

print(zak1.name)