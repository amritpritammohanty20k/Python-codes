# Factorial of a given no.

num = int(input("Enter a Number: "))

fact = 1

for i in range( 1, num + 1 ):
     fact = fact * i
     
print(f"Factorial of {i} is: {fact}")

# 5! = 1x2x3x4x5 = 120