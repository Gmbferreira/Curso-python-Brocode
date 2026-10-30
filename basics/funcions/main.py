def happy_birthday(name, age):
    print(f"Happy birthday to {name}")
    print(F"You are {age} years old!")
    print(f"Happy birthday to {name}")

#happy_birthday("jorje", 20)

def add (x,y):
    z = x+y
    return z

def subtract (x,y):
    z = x-y
    return z

def multiply (x,y):
    z = x*y
    return z

def divide (x,y):
    z = x/y
    return z

# print(add(1,2))

def create_name(first,last):
    first = first.capitalize()
    last = last.capitalize()
    return first + " " + last

full_name = create_name("guilherme","brina")

print(full_name)


