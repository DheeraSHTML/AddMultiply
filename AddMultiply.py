def add(a,b): 
    return a+b 
def multiply(a,b):
     return a*b 
a=int(input("Enter one number: ")) 
b=int(input("Enter another number: ")) 
print("Choose one:") 
print("1 for addition") 
print("2 for multiplication") 
choice=input("Choose 1 or 2: ") 
if choice=="1": 
    print("The addition of the given numbers is", add(a,b)) 
if choice=="2": 
    print("The multiplication of the given numbers is", multiply(a,b)) 
else: 
    print("The given number is invalid")