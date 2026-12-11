class car:
    total_car = 0

    def __init__(self,brand,model):
        self.brand=brand
        self.model=model
        car.total_car+=1
    def fullname(self):
        return f"{self.brand} {self.model}"
    def get_brand(self):
        return self.brand + "!"
    def fuel_type(self):
        return "petrol or diesel"
    
class ElectricCar(car):
    def __init__(self, brand, model,battery_size):
        super().__init__(brand, model)
        self.battery_size = battery_size
    def fuel_type(self):
        return "Electric charge"

tesla=ElectricCar("tesla","model s","85kwh")

print(tesla.fullname())
print(tesla.get_brand())

mycar= car("toyota","corolla")

print(mycar.fuel_type())
print(tesla.fuel_type())
# print(mycar.brand)
# print(mycar.model)
# print(mycar.fullname())
print(car.total_car)