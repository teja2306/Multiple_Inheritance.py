class Alpha:
    def fun1(self):
        print("i am alpha")
class Beta:
    def fun1(self):
        print("i am beta")
class Gamma(Alpha,Beta):
    pass
g=Gamma()
g.fun1()