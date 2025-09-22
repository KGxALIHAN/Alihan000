class Human :
    def __init__(self, name, age):
        self.name=name
        self.age=age
    def __str__(self):
        return f"Human {self.name}, age {self.age}"
    
Alihan = Human("alihan", 19)
print(Alihan)


    