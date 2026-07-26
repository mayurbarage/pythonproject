test = input("Enter a string :").lower()
for ch in test:
    char_cnt = 0
    if test.count(ch) == 1:
        char_cnt = 0
    else:
        char_cnt = char_cnt + 1
        break

if char_cnt == 0:
    print("true")
else:
    print("false")