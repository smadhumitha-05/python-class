# method 1-import full module
import module1
print(module1.userData)

# method 2-import specific variable
from module1 import userData
print(userData)

# method 3-import module with alias
import module1 as m1
print(m1.userData)
