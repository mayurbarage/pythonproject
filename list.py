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