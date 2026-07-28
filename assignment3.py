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


#21- WAP that takes a list of numbers as input. Rotate the list to the right by k steps,
# where k is also provided by the user. For example, rotating [1, 2, 3, 4, 5] by 2 steps gives [4, 5, 1, 2, 3].

inp = []
out  = []
for i in range(0,5):
    num = int(input(f"Enter element {i+1} for first list : "))
    inp.append(num)

k = int(input("Enter a rotation by number : "))

print(f"Input integer list is : {inp}")

out1 = inp[k+1::]
out2 = inp[:k+1:]
out = out1 + out2

print(f"Output rotated integer list is : {out}")

#22- WAP to take a string as input. Print the string in reverse order, but keep the
# positions of digits and special characters unchanged.

#
#
#
#
#
#




#23- WAP that accepts a list of integers. Find the three largest distinct elements in the
# list and print them. If the list has fewer than three distinct elements, indicate so.

inp = []
out = []
out1 = []
cnt = 0
for i in range(0,5):
    num = int(input(f"Enter number {i+1} : "))
    inp.append(num)

out1 = sorted(inp)
out2 = out1[::-1]

for num1 in out2:
    if num1 not in out and cnt < 3:
        out.append(num1)
        cnt = cnt + 1

if cnt == 3:
    print(f"Find the max 3 distinct numbers {out} : ")
else:
    print(f"There are no 3 distinct numbers : ")


#24-WAP that accepts a string as input. Find and print the first repeated character in
# the string. If no characters are repeated, print an appropriate message.

strng = input(f"Enter a string : ").lower()
out = ""
flag = "N"
for ch in strng:
    if ch not in out:
        out = out + ch
    else:
        flag = "Y"
        break

if flag == "Y":
    print(f"First repeated character in {strng} is {ch}")
else:
    print(f"String has no repeated charater")


# 25- WAP to accept a list of numbers. For each number, if it is divisible by 3,
# multiply it by 2. If it is divisible by 5, add 5 to it. If it is divisible by both 3 and 5, divide it by 3.
# Print the updated list.

inp = []
out = []
cnt = 0
for i in range(0,5):
    num = int(input(f"Enter number {i+1} : "))
    inp.append(num)

print(f"Input integer list is {inp}")

for num1 in inp:
    if num1 % 3 == 0 and num1 % 5 == 0:
        out.append(int(num1 / 3))
    elif num1 % 3 == 0:
        out.append(num1 * 2)
    elif num1 % 5 == 0:
        out.append(num1 + 5)
    else:
        out.append(num1)

print(f"Updated output integer list is {out}")

#26-WAP that accepts two lists of integers. Check if the two lists are rotations of each other

inp1 = []
inp2 = []
out = []
for i in range(0,5):
    num1 = int(input(f"Enter number {i+1} of first list : "))
    inp1.append(num1)

print(f"First integer list is {inp1}")


for j in range(0,5):
    num2 = int(input(f"Enter number {j+1} of second list : "))
    inp2.append(num2)

print(f"Second integer list is {inp2}")


for k in range(len(inp1) - 1, -1, -1):
    out.append(inp1[k])

print(f"Output list after reversal of first list is {out} ")

if out == inp2:
    print(f"Both lists are rotation of each other")
else:
    print(f"Both lists are not a rotation of each other")


#27- WAP to take a list of strings as input. Find and print the longest common prefix
# among all the strings. If there is no common prefix, print "No common prefix".


# inp = []
# out = ""
# hold = ""
# held_cnt = 0

# cnt = 0

# for i in range(0,3):
#     ch = input(f"Enter string no. {i+1} : ")
#     inp.append(ch)

# print(f"Input string list is {inp}")
# k  = 0
# for i in range(0,len(inp)):
#     k = i + 1
#     for j in range(k,len(inp)):
#         # print(inp[i], inp[j])
#         held_cnt = cnt
#         # print(f"held_cnt is {held_cnt}")
#         out = ""
#         # print(f"out is {out}")
#         for ch in inp[i]:
#             print(f"ch is {ch}")
#             print(f"inp is {inp[j][0]}")
#             t = 0
#             if ch != inp[j][t]:
#                 print("we are here")
#                 cnt = 0
#                 break
#             elif ch == inp[j][t+1]:
#                 print(f"Next inp is {inp[j][t+1]}")
#                 cnt = cnt + 1
#                 out = out + ch
#                 t = t + 1
#         if held_cnt < cnt:
#             held_cnt = cnt
#             hold = out

# if cnt > 0:
#     print(f"The max common prefix is {out}")
# else:
#     print(f"There is no max common prefix")


#28- WAP that accepts a list of numbers as input. Remove all duplicate elements,
# keeping only their first occurrences, and print the updated list.


inp = []
out = []

for i in range(0,5):
    num = int(input(f"Enter integer no. {i+1} : "))
    inp.append(num)

print(f"Input integer list is {inp}")

for num in inp:
    if num not in out:
        out.append(num)

print(f"Output unique integer list is {out}")



#29- WAP where the user inputs a string and a list of integers representing indices.
# Remove the characters at the specified indices from the string and print the updated string.


inp = []
out = []

for i in range(0,5):
    num = int(input(f"Enter integer no. {i+1} : "))
    inp.append(num)

print(f"Input integer list is {inp}")

k = int(input(f"Enter a index position to be removed from list : "))

for i in range(0, len(inp)):
    if i !=k:
        out.append(inp[i])


print(f"Output integer list is {out}")


#30- WAP to accept a list of integers as input. Find and print all the elements whose
# value is greater than the sum of their neighbors.

inp = []
out = []

for i in range(0,5):
    num = int(input(f"Enter integer no. {i+1} : "))
    inp.append(num)

print(f"Input integer list is {inp}")

for i in range(0, len(inp)):
    self_num = inp[i]
    
    if i == 0:
        neighbor_sum = inp[i+1]
        
    elif i == len(inp) - 1:  
        neighbor_sum = inp[i-1]
        
    else:
        neighbor_sum = inp[i-1] + inp[i+1]
        
    if self_num > neighbor_sum:
        out.append(self_num)

print(f"Elements greater than the sum of their neighbors: {out}") 
        
#31-Write a program to take a string as input. Generate and print all possible substrings of the
# string. Substrings should appear in the order they appear in the string.

strng = input(f"Enter a string : ")
sub_strng = []
len_strng = len(strng)
k = 0
for i in range(0,len_strng):
    for j in range(i+1, len_strng+1):
        ch = strng[i:j]
        sub_strng.append(ch)

print(f"All possible substrings: {sub_strng}")


#32- WAP to accept a list of integers and sort it such that all odd numbers appear
# before even numbers, but both groups remain sorted internally. For example, [5, 2, 9, 8,
# 3] should become [3, 5, 9, 2, 8].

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