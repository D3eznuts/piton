# cast from str to int
str_numbers = "456"
str_numbers_to_int = int(str_numbers)
print("Before casting :", str_numbers, ", the data type is", type(str_numbers))
print("After casting :", str_numbers_to_int, ", the data type is", type(str_numbers_to_int))


#OUTPUT
# Before casting : 456 , the data type is <class 'str'>
# After casting : 456 , the data type is <class 'int'>


# casting from int to str
integer = 12345
integer_to_str = str(integer)
print("Before casting :", integer, ", the data type is", type(integer))
print("After casting :", integer_to_str, ", the data type is", type(integer_to_str))

#OUTPUT
# Before casting : 12345 , the data type is <class 'int'>
# After casting : 12345 , the data type is <class 'str'>


# casting from int to bool
num_int = 1
num_bool = bool(num_int)
print(num_bool, type(num_bool))

num_int = 0
num_bool = bool(num_int)
print(num_bool, type(num_bool))

#OUTPUT
# True <class 'bool'>
# False <class 'bool'>

a = True
b = True
print(a and b)   # True
print(a or b)    # True
print(not b)     # False

# logic with numbers
print(5 > 6 and 6 < 7)

#OUTPUT
#True
#True
#False
#False

# Equal to
print(8 == 8)
# Not equal to
print(8 != 9)
# Greater than
print(8 > 9)
# Less than
print(8 < 9)
# Less than or equal to
print(8 <= 9)
# Greater than or equal to
print(9 >= 9)

#OUTPUT
#True
#True
#False
#False
#True
#True

e = 8
f = 2
# Summation
sum = e + f
print(f"The sum of e with f is : {sum}\n")

# Reduction
red = e - f
print(f"The reduction of e with f is : {red}\n")

# Multiplication
multi = e * f
print(f"The multipication of e with f is : {multi}\n")

# Division
divi = e / f
print(f"The quotient of e with f is : {divi}\n")

# Modulo
mod = e % f
print(f"The remainder of e with f is : {mod}\n")

# Power
pow = e ** f
print(f"The power of e of f is : {pow}\n")

#OUTPUT
#The sum of e with f is : 10
#The reduction of e with f is : 6
#The multipication of e with f is : 16
#The quotient of e with f is : 4.0
#The remainder of e with f is : 0
#The power of e of f is : 64