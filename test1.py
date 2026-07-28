inp = []
out  = []
for i in range(0,6):
    num = int(input(f"Enter element {i+1} for first list : "))
    inp.append(num)

sum = 0 
for num in inp: 
    print(num)
    if num % 2 != 0 and num > 10:
        sum = sum + num


print(f"Output sum is {sum} : ")