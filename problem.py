# *****
# *****
# *****
# *****
# *****
n = int(input("Enter the number:"))
for i in range (1,n+1):
    for j in range (1,n+1):
        print("*", end=" ")
    print()



# *
# **
# ***
# ****
# *****

n = 5
for i in range (1,6):
    for j in range (1,i+1):
        print("x", end=" ")
    print()



# *****
# ****
# ***
# **
# *
n = int(input("Enter the number: "))
for i in range (n,0,-1):
    for j in range (i,0,-1):
        print("#",end=" ")
    print()


# 1
# 12
# 123
# 1234
# 12345


n = 5
for i in range (1,6):
    for j in range (1,i+1):
        print(j, end=" ")
    print()
