# 1)swap two elements at given indices
numbers=[23,65,19,90]
def swap_elements(a,b):
    numbers[a],numbers[b]=numbers[b],numbers[a]
print("original",numbers)
swap_elements(0,2)
print("swapped",numbers)
            
            
            
# 2) check if list palindrome
numbers=[1,2,3,2,1]
def check_palindrome(lst):   
    return lst==lst[::-1]

print("Is palindrome:",check_palindrome(numbers))