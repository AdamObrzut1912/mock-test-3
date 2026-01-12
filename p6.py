class C:
    def __init__(self, first_name, last_name, age):
        self.name = first_name
        self.surname = last_name
        self.age = age
        self.initial = self.name[0]+self.surname[0]+str(self.age)

    def check(self):
        if self.age > 18:
            return ((self.initial[:2]).upper())+self.initial[2:]
        else: 
            return ((self.initial[:2]).lower())+self.initial[2:]

person1 = C("John", "May", 21)
print(person1.check())
person2 = C("Anna", "Brown", 17)
print(person2.check())