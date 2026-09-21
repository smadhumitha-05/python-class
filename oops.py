# class A:
#     username="madhu" 
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#         print("Name is ",self.name)
#     def f1(self):
#         print("Function is working...")
# obj=A("Madhu",20)
# obj.f1()
        
# encapsulation 
# 1)public variable
class student:
    def __init__(self):
        self.name="Madhu"
obj=student()
print(obj.name)

#2)protector variable
class student:
    def __init__(self):
        self._name="Madhu"
obj=student()
print(obj._name)

# 3)private variable
class student:
    def __init__(self):
        self.__name="Madhu"
obj=student()
print(obj.__name)