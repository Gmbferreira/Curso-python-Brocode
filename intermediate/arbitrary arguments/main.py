def add(*args):
    total = 0
    for arg in args:
      total += arg
    return total

#print(add(1,2,3,4))


def print_adress(**kwargs):
   for key,value in kwargs.items():
      print(f"{key}: {value}")

print_adress(street="123 fate St.",
             city="Detroit",
             state="MI",
             zip="54321")
