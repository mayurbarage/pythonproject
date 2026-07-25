test = input("Enter a string :")  #banana
lst = test.lower()
out = ""
max_cnt = 0
second_max_cnt = 0
length = len(lst)
unique_char = []
counts = []

for i in range(0, length):
    char = lst[i]
    if char not in unique_char:
        unique_char.append(char)
        cnt = 0
        for j in range(0, length):
            if lst[j] == char:
                cnt = cnt + 1
        counts.append(cnt)   

for c in counts:
    if c > max_cnt:
        max_cnt = c

for c in counts:
    if c < max_cnt and c > second_max_cnt:
        second_max_cnt = c

if second_max_cnt == 0:
    second_max_cnt = max_cnt                

for i in range(len(unique_char)):
    if counts[i] == second_max_cnt:
        out = unique_char[i]
        break


print("The second most frequent character is:", out)
        