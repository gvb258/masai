number = int(input("Enter a 3 digit number : "))
ones = number % 10
tens = (number // 10) % 10
hundreds = number // 100
print("Hundreds :" + str(hundreds) + " Tens : " + str(tens) + " Ones : " + str(ones))