# =========================
# Conditionals & Loops Demo
# =========================

# Using If-Else
try:
    your_GPA = float(input("Enter your GPA: "))
    if 4.0 >= your_GPA >= 0.0:
        if 4.0 >= your_GPA >= 3.80:
            print(f"Damn you've got a magna cumlaude with your {your_GPA} GPA")
        elif 3.50 <= your_GPA < 3.80:
            print(f"Cool!! You've got a cumlaude with your {your_GPA} GPA")
        elif 3.00 <= your_GPA < 3.50:
            print(f"You've got a stable GPA tho")
        elif your_GPA < 3.0:
            print(f"You need a stable GPA")
    else:
        print(f"Sorry, your GPA {your_GPA} is out of range and invalid")
except:
    print("Please enter a valid GPA")

# Output (hidden example):
# Enter your GPA: 3.9
# Damn you've got a magna cumlaude with your 3.9 GPA

print("\n" + "=" * 50 + "\n")

# Using match-case
try:
    status_code = int(input("Enter your status code: "))
    print("Your code means")
    match status_code:
        case 200:
            print("Success!")
        case 400:
            print("Bad Request")
        case 401:
            print("Unauthorized")
        case 402:
            print("Payment Required")
        case 403:
            print("Forbidden")
        case 404:
            print("Not Found")
        case 500:
            print("Internal Server Error")
        case _:
            print("Unknown status code")
except:
    print("Please enter a valid status code")

# Output (hidden example):
# Enter your status code: 404
# Your code means
# Not Found

print("\n" + "=" * 50 + "\n")

# Ternary
a = 3
b = "Even Numbers" if a % 2 == 0 else "Odd Numbers"
print(b)

# Output (hidden):
# Odd Numbers

print("\n" + "=" * 50 + "\n")

# Using Loops
for i in range(5):
    print(i)

# Output (hidden):
# 0
# 1
# 2
# 3
# 4

print("\n" + "=" * 50 + "\n")

# For loop with range
for i in range(5):
    print("Data science is easy!")
print(50 * "=")
for i in range(1, 5, 2):
    print("Data science is easy!")

# Output (hidden):
# Data science is easy!
# Data science is easy!
# Data science is easy!
# Data science is easy!
# Data science is easy!
# ==================================================
# Data science is easy!
# Data science is easy!

print("\n" + "=" * 50 + "\n")

# Looping through string
word = "I want to master data science"
for letter in word:
    print(letter)

# Output (hidden):
# I
#  
# w
# a
# n
# t
#  
# t
# o
#  
# m
# a
# s
# t
# e
# r
#  
# d
# a
# t
# a
#  
# s
# c
# i
# e
# n
# c
# e

print("\n" + "=" * 50 + "\n")

# Using enumerate
for m, n in enumerate(word):
    print(f"Index {m}. {n}")

# Output (hidden):
# Index 0. I
# Index 1.  
# Index 2. w
# Index 3. a
# Index 4. n
# Index 5. t
# Index 6.  
# Index 7. t
# Index 8. o
# Index 9.  
# Index 10. m
# ...
# Index 28. e

print("\n" + "=" * 50 + "\n")

# Backwards loop
for i in range(5, 1, -1):
    print("I want big data's")

# Output (hidden):
# I want big data's
# I want big data's
# I want big data's
# I want big data's

print("\n" + "=" * 50 + "\n")

# Keyword control
for i in range(5):
    if i == 2:
        continue
    if i == 4:
        break
    print(i)

# Output (hidden):
# 0
# 1
# 3

print("\n" + "=" * 50 + "\n")

# While loop
count = 0
while count < 4:
    print("Keep the spirits up interns!")
    count += 1

# Output (hidden):
# Keep the spirits up interns!
# Keep the spirits up interns!
# Keep the spirits up interns!
# Keep the spirits up interns!