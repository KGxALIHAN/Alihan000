class Flyble:
    def fly(self):
        print("я умею летать, потому что я утка")
class Swimble:
    def swim(self):
        print("я умею плавать, потому что я утка")
class Duck(Flyble, Swimble):
    pass
class Fish:
    def fly(self):
        print("я умею летать,потому что я рыба!")
    def swim(self):
        print("я умею плавать!,потому что я рыба!")
    pass
duck1 = Duck()
duck1.fly()
duck1.swim()
fish1 = Fish()
fish1.fly()
fish1.swim()