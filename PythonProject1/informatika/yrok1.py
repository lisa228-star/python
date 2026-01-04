name = str(input("what's your name? "))
surname = str(input("what's your surname? "))
age = int(input("what's your age? "))


print("hi, " + name + ", " + surname + ", ", age)

# Types
# str=text
# int=number
# float= 1,3 ...
# bool = True, False

# Operations

x = int(input("1 number"))
y = int(input("2 number"))
print(x + y) #+
print(x - y) #-
print(x * y) #*
print(x / y) #/ (can be 3.5)
print(x // y) #/ (can't be 3.5 , only 3)
print(x ** y) # x in y

#if, else
a = 5
b = 8

if a > b:
    print(a - b)
else:
    print(b - a)
