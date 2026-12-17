


'''
INtroduction to oop

Class & object

'''




"""  self.name=name     
        self.brand=brand are called attributes
        self.color=color 

        methods are functions in oop
"""
       
#create an object

#this is called object

"""# print(f"{toyota.name},{toyota.brand} is {toyota.color} color")
# print(f"{bmw.name},{bmw.brand} is {bmw.color} color")
# print(f"{byd.name},{byd.brand} is {byd.color} color")
# print(f"{car4.name},{car4.brand} is {car4.color} color")

# it is called method
toyota.display()  
bmw.display()
byd.display()
car4.display()
"""




class Car:
  def __init__(self,name,color,brand):
    self.name=name
    self.color=color
    self.brand=brand
    self.speed=30    

  def drive(self):
    print(f"{self.name} is driving")

  def stop(self):
    print(f"{self.name} stopped")

  def accreate(self):
    self.speed+=10
    print(f"{self.name} is {self.speed}")

toyota=Car("toyota rush","white","japan brand") 
bmw=Car("Bmw m3","black","German brand") 
byd=Car("Byd","white pale","China brand")
car4=Car("GG","red","myanmar brand")

toyota.drive()
bmw.drive()
byd.drive()
byd.accreate()