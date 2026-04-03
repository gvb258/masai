# check given number is prime number
def is_prime_number(n):
    for i in range(2,n) :
        if n % i == 0:
            return False
        
        return True
number=17
if is_prime_number(number):
    print(f"{number} is a prime number")
else:
    print(f"{number} is not a prime number")


#--------------------------------------------------------------------------------   
# convert to celsius to fahrenheit
# def celsius_to_fahrenheit(c):
#     F = (c*9/5)+32
#     return print(F)
# celsius_to_fahrenheit(25)

#--------------------------------------------------------------------------------   
# # countdown from 10 to 0
# def countdown ():
#     for i in range(10,0,-1):
#         print (i)
#     print("GO!")

# countdown()
    

#--------------------------------------------------------------------------------
# # welcome message

# def welcome(your_name):
#     print("Welcome",your_name,"to python programming!")
#     print("Let's learn functions together!")
# welcome("vijay")


#--------------------------------------------------------------------------------
# #print circle area given radius

# pi = 3.14159

# def circle_area (r) :
          
#       global pi
#       res = pi*r*r
#       return print(res)

# circle_area(5)

#--------------------------------------------------------------------------------

# prints a line of 30 dashes
# def print_separator():

#     return print('-'*30)

# print_separator()

#--------------------------------------------------------------------------------

# #print hello world when call greet function
# def greet() :
#     return "Hello world!"

# print(greet())

#--------------------------------------------------------------------------------

# #simple function
# def print_name(name="vijay"):
#     print("username is ",name)
    
# print_name()