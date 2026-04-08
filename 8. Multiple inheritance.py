class Father:
    def showFather(self):
        print("Father")
        
class Mother:
    def showMother(self):
        print("Mother")

class Child(Father, Mother):
    pass

c = Child()
c.showFather()
c.showMother()