# Class
class Animal:
    # Class Attributes
    # These are attributes that is shared in all class instances.
    id_counter = 1
    animals = []

    def __init__(self, name, gender, sound):   # Constructor (via Dunder Method)
        # Instance Attributes
        self.id = self.id_counter
        self.name = name
        self.gender = gender
        self.sound = sound

        Animal.id_counter += 1
        Animal.animals.append(self)
        print(f"{self.name} is created successfully.")

    # Dunder Method: Representation
    def __repr__(self):
        return self.name

    # Instance Method: The method is binded to the instance
    def speak(self):
        print(f"{self.name} says {self.sound}")

    # Class Method: The method is in the class itself
    @classmethod
    def remove(cls, id):
        # TODO:
        # 1. Add a checker if the given if param is valid.
        # 2. Add the actual name of the removed instance in the successful message.

        animal_name = None
        for animal in cls.animals:
            if animal.id == id:
                animal_name = animal
                break

        if animal_name is None:
            print(f"Animal id: {id} not found")
            return

        cls.animals = [x for x in cls.animals if x.id != id]
        print(f"Animal id {id} named {animal_name} is removed successfully.")

dog1 = Animal('Browny', 'Male', 'Arp!')
dog2 = Animal('Blacky', 'Female', 'Woof!')
cat = Animal('Garfield', 'Female', 'Meow!')

print(Animal.animals)

Animal.remove(20)

print(Animal.animals)