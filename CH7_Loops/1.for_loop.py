# for i in range(1,11):                                                             
#     if i == 6:
#         break                          #break
#     print(i)

# for i in range(1,11):
#     if i==4 or i==7:                   # continue
#         continue
#     print(i)

# for i in range(1,6):
#     if i == 3:
#         pass                            # pass
#         print("Reached Three")
#     print(i)

# l = [1,.14,False,'amrit']
# for i in l:                                 // PRINTING LIST USING FOR LOOP
#     print(i)

# for item in l:
#     print(item)
#                                            // For loop with Else                                                    
# else:
#     print("Empty")



''' NESTED FOR LOOP '''
                                        # i = iteration (a whole complete loop /  loop count = 1)
# for i in range(1,4):                  # Outer loop 3 iterations () 
#     for j in range(1,4):              # 3 iterations [1 2 3]
#         print("*", end="")            # Unlike "print()" "end" prints in one single line
#     print()                           # New line after each tym a iteration 
              
 #  So the output is..
                        
'''
***
***                       
***   
 
 // Logic:  
   
   1. For each Iterations of outer loop, Inner loop will executes all of its value till the condition becomes True.
   
   2. Outer loop decides the frequency of executation and The no of Rows, inner loops gives value and decides the No of Columns
 
 '''


# for i in range(1,4):
#     for j in range(1,3):
#         print(i,j)

# for i in range(1,4):
#     for j in range(1,4):       
#         print(i*j,end="")
#     print()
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
# for i in range(5):
#     print(i)

# for j in range(10):
#     print(j,end="")   //end='' prints in a single line
    
#Q.1 create a rectangle containing 5 rows and 6 stars

# for i in range(1,6):
#     for j in range(1,7):
#         print("*",end="")
#     print() 

# Printing numbers

# for i in range(1,4):
#     for j in range(1,4):
#         print(i,end="")
#     print()

# for i in range(1,5):
#     for j in range(1, i+1):     # increasing order
#         print(j,end="")
#     print()

# for i in range(1,5):
#     for j in range(4,i-1,-1):
#         print(j,end="")
#     print()

# for i in range(1,4):
#     for j in range(5,i,-1):    # outer loop mentioned 3 rows to print
#         print(j, end="")
#     print()

# for i in range(4,0,-1):
#     for j in range(1,i+1):
#         print(i+j, end="")
#     print() 

# for i in range(1,5):
#     for j in range(i):
#         print(i, end="")
#     print()

# for i in range(2,26):
#     for j in range(1,11):
#         print(i*j, end="\t")   # Tables from 2-25
#     print()

# for a in range(2,7):
#     for b in range(1,a):
#         print(a,b)

# for a in range(2,7):
#     for b in range(1,a):
#         print(a,b,end="\t")
#     print()

# for i in range(5):
#     print(i)
#     for j in range(10):
#         print(j,end="")
#     print()
