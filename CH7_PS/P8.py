# Multiplication table by reversed order


n = int(input("Enter a number: "))
#                                            // CORRECT ORDER
# for i in range(1,11):
#     print(f"{n} X {i} = {n*i}")

for i in range(1,11):
     print(f"{n} X {11-i} = {n*(11-i)}")
