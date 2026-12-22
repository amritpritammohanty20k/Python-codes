#  TYPE

# a = 10
# print(type(a))

# CONVERSION 


# print(type(str(a)))

# ID - It gives a identity number to a object for rest of it lifetime
# that number is not neceserrily means smt.
 
# x = 45
# y = 89
# z = [1,2,3]
# xi = z

# z.append(4)  # for refference 

# print(id(x))
# print(id(y))
# print(id(z))
# print(id(xi))

# ISINSTANCE()

# it cheacks if a object belongs to a perticular class/type
# retuns value in T/F

# n = "Amrit"
# print(isinstance(n, str))

# m = 93
# print(isinstance(m, int))

# j = [1,8,6]
# print(isinstance(j, tuple))

# INPUT Is  An INTEGER Or Not

# age = input("Enter ur age: ")

# if isinstance(age, int):
#     print("\nAge is an integer")
# else:
#     print("\nNot an integer")
    # This code does not work because input type always returns in str

# ....>
# age = int(input("Enter ur age"))
# if isinstance(age, int):
#     print("Valid integer")
# else:
#     print("Ivalid Integer")

'''Q1. Online checking checkout'''


# Check_logged_in = input("Are u logged in [yes/no] ").strip().lower()
# cart_item = 3
# payment_sts = True

# if Check_logged_in == "yes" and cart_item > 0 and payment_sts == True:
#     print("Order Placed Succesfully")
# else:
#     print("Order Cannot Placed")

''' Q2. User login Validatation '''

# username = input("Enter your username: ").strip() 

# if len(username) >= 5 and len(username) <= 40 :
#     print("USERNAME ACCEPTED")
# else:
#     print("INVALID USERNAME")


'''Q3. Online payment Validation'''

# amount = float(input("Enter Payment Amount {$}:  "))

# if amount < 1:
#     print("Invalid Payment")
# elif 1 <= amount <=4999:
#     print("Standard Payment")
# elif amount >= 5000:
#     print("High-Value Payment")
# else:
#     print("Payment Canceled")

'''Q4. Access Control'''

# FLAW -  user must input character capitalized or unles it won't work!!

# logged_in = True

# role = input("Select from catagory:  [STUDENT] [SECURITY] [ADMIN] ").strip()
                                                                  
# allowed_roles = {"ADMIN", "SECURITY"}
                                                                            
# if logged_in and role in allowed_roles:
#     print("Access Granted Successfully")
# else:
#     print("Access Denied")

'''Q5 Student performance analyzer'''

# marks = [78,40,13,96,99]

# total_marks = sum(marks)

# avg = total_marks/len(marks)

# highest = max(marks)
# lowest = min(marks)     

# count passing no [should be >=40]

# passed = 0

# for mark in marks:
#     if mark >= 40:
#         passed += 1

# Checking overall result

# if passed == len(marks):
#     result = "PASS"
# else:
    # result = "FAIL"

# # Displaying resulgts
# print("Total_Marks: ", total_marks)
# print("Avarage: ",avg)
# print("Highest Number is: ",highest)
# print("Lowest number is: ",lowest)
# print("Subject passed: ",passed)
# print("Result: ",result)

# ................................................PRACTICE LOOPS....................................................................

# for i in range(1,11):                                                              i = iteration (a whole complete loop or 1 loop)
#     if i == 6:
#         break                     #break
#     print(i)

# for i in range(1,11):
#     if i==4 or i==7:              # continue
#         continue
#     print(i)

# for i in range(1,6):
#     if i == 3:
#         pass                            # pass
#         print("Reached Three")
#     print(i)

# Nested for loops

# for i in range(1,4):    # outer loop 3 iterations(1 complete loop)
#     for j in range(1,4): # sm 3 iterations
#         print("*", end="")               # unlike "print()" "end" prints in one single line
#     print()   # new line after each tym a iteration 
               #  so output is 
                        
'''***
   ***
   ***    Output's Syntax :  outer loop gives the value and 
                                                          inner loops gives the frequency of execution of the code'''

# for i in range(1,4):
#     for j in range(1,3):
#         print(i,j)

for i in range(1,4):
    for j in range(1,4):       
        print(i*j,end="")
    print()
"""Syntax:
i = 1,2,3(values), j = 1,2,3 (3 iterations)

1 1 = 1
1 2 = 2
1 3 = 3
2 1 = 2
2 2 = 4 
2 3 = 6
3 1 = 3 
3 2 = 6
3 3 = 9

output - 123
         246
         369
"""