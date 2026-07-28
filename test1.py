inp = []
out1 = []
out2 = []
out = []

for i in range(0,5):
    num = int(input(f"Enter a number {i+1} : "))
    inp.append(num)

print(f"Input integer list is {inp} ")

for num in inp:
    if num % 2 == 0:
        out1.append(num)
    else:
        out2.append(num)

out = sorted(out2) + sorted(out1)

print(f"Output merged sorted list is : {out} ")