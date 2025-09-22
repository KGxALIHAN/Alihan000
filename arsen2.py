class Boat:
    def __init__(self, name, color):
        self.name=name
        self.color=color
    def swim(self):
        return f"  {self.name}, {self.color} умею плавать"
class Supercar:
    def __init__(self, name, color):
        self.name=name
        self.color=color
    def ride(self):
        return f" {self.name}, {self.color} умею ездить"
class victoria(Boat, Supercar):
    def __init__(self, name, color):
        super().__init__(name, color)

victoria1=victoria("victoria", "dimond")
print(victoria1.ride())
print(victoria1.swim())
