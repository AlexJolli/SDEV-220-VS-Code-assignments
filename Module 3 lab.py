
class Vehicle:
    def __init__(self, type):
        self.type = type
class Automobile(Vehicle):
    def __init__(self, year, make, model, doors, roof):
        super().__init__("car")
        self.year = year
        self.make = make
        self.model = model
        self.doors = doors
        self.roof = roof

year = input("What year was the car made?\n")
make = input("What is the make of the car? \n")
model = input("What is the cars model?\n")
doors = "0"
while doors != "2" and doors != "4":
    doors = input("How many doors does the car have?\nType either 2 or 4\n")
roof = "none"
while roof != "solid" and roof != "sun roof":
    roof = input("What kind of roof does the car have?\nType either solid or sun roof\n")

car1 = Automobile(year, make, model, doors, roof)

print(f"\n\nVehicle type: {car1.type}\nYear: {car1.year}\nMake: {car1.make}\nModel: {car1.model}\nNumber of doors: {car1.doors}\nRoof type: {car1.roof}")