x = 5
if (type(x) is int):
    print("True")
else:
    print("false")    

x = 5.5
if (type(x) is not float):
    print("True")
else:
    print("False")

x = 20
y = 20     

if(x and y):
    print("x and y have SAME IDENTITY")

x = 40
y = 30

if(x is not y):
    print("x and y have DIFFERENT IDENTITY")
        

list = [10 , 20 , 30 , 40 , 50]
if 30 in list:
    print("Match is found")
if 100 not in list:
    print("Match not found")            

x = 5 #0101
y = 3 #0011

print("OR operator")
print(x | y) #0111

print("AND operator")
print(x & y) #0001

print("XOR operator")
print(x ^ y) #0110

print("NOT operator")
print(~y) 
