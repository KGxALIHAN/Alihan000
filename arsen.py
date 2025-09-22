class Human:
    def __init__(self, name, age):
        self.name=name
        self.age=age
    def __str__(self):
        return f"Human {self.name}, age {self.age}"
class Child(Human):
    def __init__(self, name, age, toy):
        super().__init__(name, age)
        self.toy=toy
    def __str__(self):
        return f"Child {self.name}, age {self.age}, toy {self.toy}"
    


    
Alihan = Human("alihan", 19)
print(Alihan)
Arsen = Child("arsen", 15, "toygun")
print(Arsen)


