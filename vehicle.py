class vehicle:
    def __init__(self,maxspeed,mileage):
        self.maxspeed=maxspeed
        self.mileage=mileage
    def printdetails(self):
        print("The maximum speed of the vehicle is ",self.maxspeed)
        print("The mileage of the vehicle is ",self.mileage)
ferrari=vehicle(300,15)
porche=vehicle(250,16)
ferrari.printdetails()
porche.printdetails()