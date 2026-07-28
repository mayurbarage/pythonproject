# 1- WAP to take a list of n characters as input and convert a list of characters into a string.
lst = []
out = ''
for i in range(0,5):
    elem=input(f"Enter {i+1} element: ")
    lst.append(elem)
    out = out+lst[i]
print(f"{out}")

# 2- WAP to get unique values from a list from an entered list of n elements of the user.

lst = []
out = []
for i in range(0,5):
    elem=input(f"Enter {i+1} element: ")
    lst.append(elem)
print(f"Input list is {lst}")  

for j in range(0,len(lst)):
    element = lst[j]
    if element not in out:
        out.append(element)

print(f"Unique list is {out}")

# 3- WAP to take a list of n elements in a list as user input and then 
# replace elements present on the even positions by (element%10) and 
# add 10 to the element on the odd positions. Print the new list after performing these operations.

lst = []
out = []
for i in range(0,7):
    elem=input(f"Enter {i+1} element: ")
    lst.append(elem)

print(f"Input list is {lst}")  

for j in range(1,len(lst)+1):
    element = lst[j-1]
    if j % 2 == 0:           # even position element
        element = int(element) % 10
        out.append(element)
    else:                    # odd position element     
        element = int(element) + 10
        out.append(element)
    

print(f"New list is {out}")


# 4- WAP to take a list of strings of size n as input from the user and also take
# a single string as input. Check and print if that string exists in the list or not.

lst = []
for i in range(0,5):
    elem=input(f"Enter {i+1} element: ")
    lst.append(elem)
word = input("Please enter a sting: ")

print(f"Input list is {lst}")  

if word not in lst:
    print(f"This string is not present in {lst}")
else:
    print(f"This string is present in {lst}")

# 5- WAP to take a number as input and check if the number is an Armstrong number or not.

num = int(input("Enter a number: "))
hold = num
val = hold
sum = 0
i = 0
while num:            # loop to find number of digits
    digit = num % 10
    i = i + 1
    num = num // 10
while hold:            # loop to get number after operation
    digit1 = hold % 10
    sum = sum + (digit1 ** i)
    hold = hold // 10
if sum == val:
    print(f"{val} is an armstrong number of {i} digits")
else:
    print(sum)

# 6- WAP to take a list of n elements from the user and 
# replace the elements at even positions with their remainder when divided by 10. 
# For the elements at odd positions, add 10 to them. Print the new list after performing these operations.

lst = []
out = []
for i in range(0,7):
    element=int(input(f"Enter element {i+1}: "))
    lst.append(element)
print(f"Input list is {lst}")

for j in range(1,len(lst)+1):
    element = lst[j-1]
    if j % 2 == 0:
        element = element % 10
        out.append(element)
    else:
        element = element + 10
        out.append(element)

print(f"output list is {out}")


#7- WAP that takes a string as input from the user. Find and print the longest word in
# the string along with its length. Assume words are separated by spaces.

sentence=input("Please enter a sentence= ")
word=""
longest=""
for ch in sentence:
    if ch!=" ":
        word=word+ch
    else:
        if len(word)>len(longest):
            longest=word
        word=""
if len(word)>len(longest):
    longest=word
print(f"Longest word present in given string is={longest}")


# WAP that accepts a list of numbers as input. Check if each number in the list is prime
# or not. Create a new list containing True for prime numbers and False otherwise and print it.

nums = []
final = []
for i in range(0,5):
    num = int(input(f"Enter number {i+1} : "))
    nums.append(num)
print(f"input list is {nums}")

for num in nums:
    if num>1:
        for i in range(2,num):
            if num%i==0:
                final.append('false')
                break
        else:
            final.append('true')
    else:
        final.append('false')        

print(f"Output list is {final}")


# 8- WAP that takes two strings as input. Count how many characters from the first
# string appear in the second string and display the count. Ignore case sensitivity during comparison.

word1 = input("Please enter string 1 : ")
string1 = word1
word2 = input("Please enter string 2 : ")
string2 = word2
char_cnt = 0
lst1 = sorted(word1.lower())
lst2 = sorted(word2.lower())
for w in lst1:
    if w not in lst2:
        print(f"Character {w} from {string1} is not present in {string2}")
    else:
        char_cnt = char_cnt + 1
        print(f"Character {w} from {string1} is present in {string2}")
print(f"{char_cnt} characters are common between two strings")   


# 9-WAP that accepts a list of integers from the user. Replace every element in the
# list with the sum of its immediate neighbors. If there are no neighbors, keep the element unchanged.

nums = []

for i in range(0,5):
    element = int(input(f"Enter number {i+1} : "))
    nums.append(element)
print(f"Input integer list is : {nums}")

out = []

limit = len(nums)

for i in range(limit):
    if limit == 1:
        out.append(nums[i])
    elif i == 0:
        out.append(nums[i])
    elif i == (limit - 1):
        out.append(nums[i-1])
    else:
        element = nums[i-1] + nums[i+1]
        out.append(element)

print(f"Outpur integer list is : {out}")


#10 - WAP to find the second most frequently occurring character in a given string. If
# there are multiple characters with the same frequency, pick the one that appears first in the string.

test = input("Enter a string :")  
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
        

# 11- WAP that takes a string as input and checks whether all characters in the string
# are unique. Print True if all characters are unique, otherwise print False.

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


#12- WAP to accept a list of numbers and separate the even and odd numbers into two different lists. 
# Sort both lists and print them.

inp = []
out = []
out1 = []
out2 = []

for i in range(0,10):
    element = int(input(f"Enter number {i+1} : "))
    inp.append(element)

out = sorted(inp)

for num in out:
    if num % 2 == 0:
        out1.append(num)
    else:
        out2.append(num)

print(f"Even number list is {out1} : ")
print(f"Odd number list is {out2} : ")


#13- WAP where the user provides a sentence as input. Convert every vowel in the
# sentence to uppercase and every consonant to lowercase. Print the updated sentence.

statement = input("Enter a statement : ").lower()
vowels = "aeiou"
out = ""

for ch in statement:
    if ch in vowels:
        out = out + ch.upper()
    else:
        out = out + ch

print(f"Updated statement is {out}")

#14- WAP to create a new list where each element is the sum of the digits of the
# corresponding element in a user-input list. For example, if the input list is [12, 34, 56], the
# output should be [3, 7, 11].


inp = []
out = []

for i in range(0,5):
    num = int(input(f"Enter a number {i+1} : "))
    inp.append(num)

print(f"(Input integer list is{inp}")

for num in inp:
    sum = 0
    while num:
        digit = num % 10
        sum = sum + digit
        num = num // 10
    out.append(sum)

print(f"Output integer list is {out}")


#15- WAP that accepts a list of strings. Sort the strings based on their length and print
# the sorted list. In case of a tie, maintain their original order.

inp = []

for i in range(0,5):
    strng = input(f"Enter a string number {i+1} : ")
    inp.append(strng)

print(f"Input string list is{inp}")   

len_cnt = 0
hold_cnt = -1

for j in range(len(inp)):
    for k in range(0,(len(inp) - j - 1)):
        len_cnt1 = 0
        for char in inp[k]:
            len_cnt1 = len_cnt1 + 1

        len_cnt2 = 0
        for char in inp[k+1]:
            len_cnt2 = len_cnt2 + 1

        if len_cnt1 > len_cnt2:
            inp[k], inp[k + 1] = inp[k + 1], inp[k]   

print(f"Output string list is {inp}")


# 16- WAP that takes a list of integers as input. Replace each negative number with
# 0, and replace each positive number with its square. Print the updated list.

inp = []
out = []

for i in range(0,6):
    num = int(input(f"Enter number {i+1} : "))
    inp.append(num)

print(f"Input integer list is {inp}")

for num in inp:
    if num < 0:
        out.append(0)
    else:
        out.append(num ** 2)

print(f"Output integer list is {out}")


#17- WAP that takes a string and a character as input. Replace all occurrences of the
# character with its position in the string. Print the modified string.

inp = input(f"Enter a input string : ").lower()
ch = input(f"Enter a charatcer : ").lower()
out = ""
for i in range(0,len(inp)):
    if inp[i] == ch:
        out = out + str(i)
        print(str(i))
    else:
        out = out + inp[i]

print(f"Updated string is : {out}")


#18- WAP to accept a sentence and count the number of palindromic words in it.
# A word is considered palindromic if it reads the same backward as forward.

strng = input("Enter a string a input : ")

inp = strng.split()

cnt = 0

for word in inp:
    if word == word[::-1]:
        cnt = cnt + 1

print(f"Number of palindrome words in statement are : {cnt}")


#19- WAP to take two lists of integers as input. Create and print a new list that
# contains the elements from both lists but removes duplicates.

inp1 = []
inp2 = []
out  = []
for i in range(0,6):
    num1 = int(input(f"Enter element {i+1} for first list : "))
    inp1.append(num1)

for j in range(0,6):
    num2 = int(input(f"Enter element {j+1} for second list : "))
    inp2.append(num2)

for num1 in inp1:
    for num2 in inp2:
        if num1 == num2 and num1 not in out:
            out.append(num1)
            break
        else:
            out.append(num1)
            break

for num2 in inp2:
    if num2 not in out:
        out.append(num2)

print(f"Output list is {out} : ")


#20- WAP that accepts a list of numbers. Calculate and print the sum of all numbers 
# that are both odd and greater than 10.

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