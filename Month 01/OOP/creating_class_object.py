class Dog:
    species = "Canine"      #class attribute
    
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
#Creating and object of the dog class
dog1 = Dog("Bubby", 3)
print(dog1.name)
print(dog1.age)