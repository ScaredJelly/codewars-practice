"""
The goal of this kata is to train the basic OOP concepts of inheritance and method overriding.

You will be preloaded with the Animal class, so you should only edit the Cat class.

Task

Your task is to complete the Cat class which extends Animal

and replace the speak method

to return the cats name + meows.

e.g. 'Mr Whiskers meows.'

The name attribute is accessible in the class with self.name.
"""


"""
Cat = child class
Animal = parent class
We want the child to override the 'speak' method
"""


from preloaded import Animal


# Cat inherits from Animal (Animal is the parent class)
class Cat(Animal):
    def __init__(self, name):
        # Pass name up to the parent Animal class so self.name gets set there
        super().__init__(name)

    def speak(self):
        # Override the parent's speak method to return a cat-specific string
        # self.name is accessible here because Animal's __init__ set it
        return f"{self.name} meows."

# alternative:
#     def speak(self):
#         return self.name + ' meows.'