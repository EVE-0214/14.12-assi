


# class Animal:

#     def eat(self):
#         print("This animal is eating")

# class Dog(Animal):
#     pass

# my_dog=Dog()
# my_dog.eat()


# class Vehicle:
#     def __init__(self,brand,model,date):
#         self.brand=brand
#         self.model=model
#         self.date=date
         
        
#     def show_info(self):
#         print(self.brand,self.model,self.date)


# class Car(Vehicle):
#     pass

# class Mortor(Vehicle):
#     pass

# class Train(Vehicle):
#     pass

# car1=Car("Toyota","model2024",2024)
# car1.show_info()

# motorcycle=Mortor("click2034","model2034",2034)
# motorcycle.show_info()

# train1=Train("click2034","model2034",2034)
# train1.show_info()








# def Car(brand,model,date):
#     print(brand,model,date)
    
# def Motor(brand,model,date):
#     print(brand,model,date)
    
# def Train(brand,model,date):
#     print(brand,model,date)

# def Train(brand,model,date):
#     print(brand,model,date)

# def Train(brand,model,date):
#     print(brand,model,date)

# def Train(brand,model,date):
#     print(brand,model,date)

# def Train(brand,model,date):
#     print(brand,model,date)


# super().__init__(self)

class Hero: #parent class

    def __init__(self,name,health,damage):
        self.name=name
        self.health=health
        self.damage=damage
    # function (methods)
    


class Mage(Hero): #child class
      def __init__(self,name,damage,health):
         super().__init__(name,damage,health)

      def attack(self):
            print(f"{self.name} is attacking its damage is {self.damage} its health is{self.health}")
      
class Fighter(Hero): #child class
      def __init__(self,name,health,damage):
            super().__init__(name,health,damage)
      def attack(self):
            print(f"{self.name} is attacking its damage is {self.damage} its health is{self.health}")     

class Assession(Hero): #child class
      def __init__(self,name,health,damage):
            super().__init__(name,health,damage)
      def attack(self):
                    print(f"{self.name} is attacking its damage is {self.damage} its health is{self.health}")              
class Tank(Hero): #child class
      def __init__(self,name,health,damage):
              super().__init__(name,health,damage)
      def attack(self):
                  print(f"{self.name} is attacking its damage is {self.damage} its health is{self.health}")                
         
class Support(Hero): #child class
      def __init__(self,name,health,damage):
           super().__init__(name,health,damage)
      def attack(self):
         print(f"{self.name} is attacking its damage is {self.damage} its health is{self.health}")            