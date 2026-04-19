class BMW:
    def fuel_type(self):
        return "Petrol"

    def max_speed(self):
        return "250 km/h"

class Ferrari:
    def fuel_type(self):
        return "Petrol"

    def max_speed(self):
        return "340 km/h"


def car_details(car):
    print("Fuel Type:", car.fuel_type())
    print("Max Speed:", car.max_speed())
    print("-" * 30)

bmw = BMW()
ferrari = Ferrari()

car_details(bmw)
car_details(ferrari)