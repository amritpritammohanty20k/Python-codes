# multiplication Table of a given number using For loop and then While loop

nx = int(input("Enter a no for multiplication table: "))
nz = 1

for n in range(1,11):
    print(f"{n} X {nx} = {n*nx}") 

while nz <= 10:
    print(f"{nx} X {nz} = {nx*nz}")
    nz += 1