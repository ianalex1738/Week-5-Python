class Vehicle:
    def __init__(self, name):
        self.name = name
    
    def move(self):
        print(f"{self.name} is moving...")

# Different vehicle types with unique move() methods
class Car(Vehicle):
    def move(self):
        print(f"🚗 {self.name} is driving on the road!")

class Plane(Vehicle):
    def move(self):
        print(f"✈️ {self.name} is flying through the sky!")

class Boat(Vehicle):
    def move(self):
        print(f"⛵ {self.name} is sailing on the water!")

class Bike(Vehicle):
    def move(self):
        print(f"🚲 {self.name} is pedaling down the path!")

# Polymorphism in action!
def start_journey(vehicles):
    print("🚦 Starting the journey...\n")
    for vehicle in vehicles:
        vehicle.move()  # Same method call, different behaviors!
    print("\n🏁 Journey complete!")

# Create different vehicles
my_car = Car("Subaru")
my_plane = Plane("Boeing 747")
my_boat = Boat("Yacht")
my_bike = Bike("Mountain Bike")

# Put them in a list and watch polymorphism work!
all_vehicles = [my_car, my_plane, my_boat, my_bike]

# Same method call, different results for each vehicle type
start_journey(all_vehicles)