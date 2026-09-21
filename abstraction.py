# from abc import ABC,abstractmethod
# class animal(ABC):  #abstract class   
#     @abstractmethod
#     def sound(self):  #abstract method
#         pass
# class dog(animal):  #child class
#     def sound(self): 
#         print("Dog barks")
# d=dog()
# d.sound()

from abc import ABC,abstractmethod
class animal(ABC):  #abstract class
    @abstractmethod  #abstract method
    def sound(self):
        pass
class dog(animal):  #child class
    def sound(self):
        print("Dog barks")
d=dog()
d.sound()