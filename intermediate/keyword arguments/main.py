def hello(greeting,title,first,last):
    print(f"{greeting} {title} {first} {last}")

# hello ("Hello", first="Spongebob",last= "Squarepants", title="Mr.")

#for x in range(1,11):
#    print(x,end=" ") # end is a keyword argument

def get_phone(country,area,first,last):
    return (f"{country}-{area}-{first}-{last}")

phone_num = get_phone(country=55,area=12,first=3456,last=7890)
print(phone_num)