# Given Number is Prime or not.
'''
A prime number is a whole number greater than 1 that can be divided EXACTLY by only two numbers:

1. 1
2. Itself

In simple words, when you divide a prime number by any other number
 (except 1 and itself), you will always get a remainder.

 Imp: // 1 is not a prime no but 2 is the smallest Prime number //
'''

num = int(input("Enter a Number: "))

for i in range(2,num):
    if (num% i) == 0:
        print(f"{num} is not a Prime Number ")
        break
else:
    print(f"{num} is a Prime Number ")

