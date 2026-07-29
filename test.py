bookings = input_data = [("Arav", "Delhi", 5800), ("Diya", "Mumbai", 7200), ("Rohan", "Bengaluru", 6200,), ("Krishna", "Jaipur", 5700), 
                         ("Priya", "Delhi", 7200), ("Arjun", "Chennai", 6800)]

max = float('-inf')
s_name = ()
f_name = ()

for name,place,price in bookings:
    if max < price:
        max=price
        f_name=(name,place,price)

print(f"{f_name[0]} has paid highest price {f_name[2]}")

cnt = 0
sum = 0
avg = 0

for i in range (0, len(bookings)):
    cnt = cnt + 1
    sum = sum + bookings[i][2]

avg = sum / cnt

print(f"Average ticket price is {avg}")

name_p = []

for name,place,price in bookings:
    if place ==  "Delhi":
        name_p.append(name)


print(f"Persons travelling to Delhi are {name_p}")








