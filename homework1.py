class Dog:
    animal = "Dog"

    def __init__(self, breed, colour):
        self.breed = breed
        self.colour = colour


dog1 = Dog("Labrsdor", "Black")
dog2 = Dog("German Shepard", "Brown")


print("Dog 1 Details:")
print("Animal:", dog1.animal)
print("Breed:", dog1.breed)
print("Colour:", dog1.colour)


print("\nDog 2 Details:")
print("Animal:", dog2.animal)
print("Breed:", dog2.breed)
print("Colour:", dog2.colour)