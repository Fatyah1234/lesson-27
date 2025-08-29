class parrot:
    species="bird"
    def __init__(self,name):
     self.name=name
ob1=parrot("kaka")
ob2=parrot("wawa")
print(ob1.name)
print(ob2.name)
print(ob1.species)
print(ob2.species)