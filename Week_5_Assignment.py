# Base Class
class Superhero:
    def __init__(self, name, power, city):
        self.name = name
        self.power = power
        self.city = city
        self.__secret_identity = "Unknown"  # Encapsulated attribute

    def introduce(self):
        print(f"I am {self.name}, protecting {self.city}!")

    def use_power(self):
        print(f"{self.name} uses {self.power}!")

    # Encapsulation: Controlled access to secret identity
    def reveal_identity(self):
        print(f"My secret identity is {self.__secret_identity}")

    def set_identity(self, identity):
        self.__secret_identity = identity

# Subclass 1
class FlyingHero(Superhero):
    def use_power(self):
        print(f"{self.name} soars through the skies with {self.power}!")

# Subclass 2
class SpeedHero(Superhero):
    def use_power(self):
        print(f"{self.name} runs at lightning speed using {self.power}!")

# Create Superheroes
hero1 = FlyingHero("SkyFalcon", "Flight", "SkyCity")
hero2 = SpeedHero("FlashBolt", "Super Speed", "MetroZone")

# Use methods
hero1.introduce()
hero1.use_power()
hero1.set_identity("Alice Storm")
hero1.reveal_identity()

hero2.introduce()
hero2.use_power()
hero2.set_identity("Bob Swift")
hero2.reveal_identity()


# ASSIGNMENT TWO
# The parent class `Vehicle` establishes the common interface.
# It defines the `move` method that all child classes must have.
class Vehicle:
    def __init__(self, name):  # Initializes a vehicle with a name.
        self.name = name

    def move(self):
        raise NotImplementedError("Subclasses must implement the 'move' method.")
class Car(Vehicle):
    def __init__(self, name, model):
        # Call the parent class's constructor to set the name.
        super().__init__(name)
        self.model = model

    def move(self):
        print(f"The {self.name} {self.model} is driving.")

# The child class `Plane` inherits from `Vehicle`.
# It provides its own specific implementation of the `move` method.
class Plane(Vehicle):
    def __init__(self, name, airline):
        super().__init__(name)
        self.airline = airline

    def move(self):
        print(f"The {self.name} operated by {self.airline} is flying.")

# The child class `Boat` inherits from `Vehicle`.
# It provides its own specific implementation of the `move` method.
class Boat(Vehicle):
    def __init__(self, name, length_ft):
        """
        Initializes a boat with a name and length.
        """
        super().__init__(name)
        self.length_ft = length_ft

    def move(self):
        """
        Implements the `move` method specifically for a boat.
        """
        print(f"The {self.name} is sailing on the water.")
print("--- Creating vehicle objects and calling their 'move' method ---")
vehicles = [
    Car("Ford", "Mustang"),
    Plane("Boeing 747", "United Airlines"),
    Boat("Queen Anne's Revenge", 100),
]
# Iterate through the list and call the `move` method on each vehicle.
for vehicle in vehicles:
    vehicle.move()

