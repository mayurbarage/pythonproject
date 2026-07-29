# WAP to take a list of tuples as input in which each tuples contains (name,agg_percenatge).
# Find and print the name of the student who has scored the highest and second highest marks amongts all.

# inp =  []
# for i in range(0,3):
#     element = input(f"Enter a name and percentage of student {i+1} seperated by commas : ")
#     inp.append(element)

# inp_tuple = tuple(inp)

inp_tuple = input_data = [("ram",90), ("shyam",20), ("haren",80), ("shyam1",20), ("shyam2",20), ("shyam3",20), ("shyam4",40)]

max = float('-inf')
second_max = float('-inf')
s_name = ()
f_name = ()

for name,marks in inp_tuple:
    if max < marks:
        second_max = max
        s_name=(name,marks)
        max=marks
        f_name=(name,marks)
    elif marks > second_max:
        second_max = marks
        s_name=(name,marks)

print(f"{f_name[0]} has got highest percentage {f_name[1]}")
print(f"{s_name[0]} has got second highest percentage {s_name[1]}")


#wap to find highest price paid, average ticket price and persons travelling to Delhi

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
    if place ==  "Delhi" and name not in name_p:
        name_p.append(name)


print(f"Persons travelling to Delhi are {name_p}")