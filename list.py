
# WAP to list of 7 numbers as input, find and print 2nd largest unique number

l1 = [12,45,67,45,89,67]

# max1 = l1[0]   #Assume the first number is the largest
# max2 = l1[0]

# for num in l1:   #Loop through each number in the list
#     if num > max1: # Check if the current number is bigger
#         max2 = max1  # The old maximum becomes the second largest
#         max1 = num  # The current number becomes the new absolute maximum
#     elif num > max2 and num != max1:
#         max2 = num

# # Print the final result
# print("The second largest number is:", max2)

# or

# max = float('-inf')
# sec_max = float('-inf')
# for num in l1:
#     if num>max:
#         sec_max=max
#         max=num
#     elif num>sec_max and num != max:
#         sec_max=num
# print("The second largest number is:", sec_max)


# WAP to find the element that occurs maximum times in the list. If multiple elements have same highest frequency then print them all

# l2 = [2,5,2,7,5,2,8,5]
# max_freq = [0]
# high_freq = 0

# for num in l2:
#     curr_freq = 0
#     for i in l2:
#         if i == num:
#             curr_freq = curr_freq + 1

#     if curr_freq > high_freq:
#         high_freq = curr_freq
#         max_freq = num

# print(f"{num} has occured {high_freq} times and has highest frequency")

# or

# nums = [2,5,2,7,5,2,8,5]
# max_cnt = 0
# printed = []
# for num in nums:
#     if nums.count(num) > max_cnt:
#         max_cnt = nums.count(num)

# for num in nums:
#     if nums.count(num) == max_cnt and num not in printed:
#         printed.append(num)

# print(printed)



# WAP to take list of 6 words as input and print all the anagram present in the list

# words = ["silent","apply","ply","listen","enlist"]
# anagram = []
# for i in range(0,len(words)):
#     for j in range(i+1,len(words)):
#         if len(words[i]) == len(words[j]):
#             if sorted(words[i]) == sorted(words[j]):
#                 anagram.append((words[i],words[j]))
# print(anagram)


# WAP to rotate a list to the right by k positions.
#k=2

# inl = [10,20,30,40,50]
# oul = []
# k = 2
## k = k%len(inl)
# oul = inl[-k:] + inl[:-k]
# print(oul)



# WAP to take list as input and move all the zeros to the end of the list while maintaing the order of the remaining elements 

# inl = [3,0,6,7,0,8,0]
# oul = []
# cnt = 0

# for num in inl:
#     if num == 0:
#         cnt = cnt + 1
#     else:
#         oul.append(num)

# for i in range(0,cnt):
#     oul.append(0)

# print(oul)


# wap to find the longest continuos part of a list in which every element is greater than the previous element

inl = [3,5,7,2,4,6,8,1,9]
oul = []
cnt1 = 0
# cnt2 = 0
for i in range(0,len(inl)):
    j=i+1
    print(inl[j])
    #    if inl[i] > inl[i]:  # 5>3 7>5 7>2 
    #         # oul.append(inl[i])  # [3,5,]
    #         print(i,j)
    #     else:   #
    #         oul = []
    #         # cnt2 = cnt1
    #         cnt1 = 0
# print(oul)    



#wap to take 5 elements in list as input and print sum of even numbers from the list
# l1=[1,2,3,4,5]
# sum=0
# for i in range(0,len(l1)):
#     if l1[i]%2==0:
#         sum=sum+l1[i]
# print(f"Sum off even numbers from list is {sum}")


#wap to take 7 elements as input and check which all numbers are prime:

# l2=[]
# for i in range(0,7):
#     elem=input(f"Enter {i+1} element: ")
#     l2.append(elem)
# l2=[3,4,6,9,11,12,13]
# for num in l2:
#     flag=0
#     for j in range(2,num):
#         if num%j==0:
#             flag=1
#             break
#     if flag==0:
#         print(f"{num} is a prime number")

            



#wap to take 7 elements as input and check which all numbers are palindrome:

# l3=[]
# for i in range(0,7):
#     elem=input(f"Enter {i+1} element: ")
#     l3.append(elem)
# for num in l3:
#     if str(num)==str(num)[::-1]:
#         print(f"({num} is pallindrome)")



#wap to take 5 elements as input and print name of student having highest number of vowels

###### below code is wrong:
# l4=[]
# for i in range(0,5):
#     elem=input(f"Enter {i+1} element: ")
#     l4.append(elem)
# cnt_v=0
# stv_cnt=0
# temp=""
# for i in range(0,len(l4)):
#     ch = l4[i]
#     for j in ch:
#         lt=j.lower
#         if lt=="a" or lt=="e" or lt=="i" or lt=='o' or lt=="u":
#             cnt_v=cnt_v+1
#     if cnt_v>stv_cnt:
#         stv_cnt=cnt_v
#         temp=ch
# print(ch)        


#wap to take 7 numbers as input and print only unique list
# l5=[2,3,3,4,4,5,9]
# unique=[]
# for num in l5:
#     if num not in unique:
#         unique.append(num)
# print(f"unique list={unique}")
    

# find largest number from list
# l6=[-20,-80,-90,-70]
# max=float('-inf')
# for num in l6:
#     if num>max:
#         max=num 
# print(f"max is {max} ")