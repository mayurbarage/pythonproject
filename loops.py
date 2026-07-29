# for loop
# for iterator in range(start, stop, step/jump/direction):
#       operation/iteration

# person a carrying a package from point A to point B with sending a message back at each km 
# that message is secure, so this phenomenon is loop
# where person is a iterator, point A is the start, point B is the stop, and each km 
# is the step/jump/direction. The operation/iteration is sending a message back at each km.

# x=2
# for i in range(0,5,1):
#     x=x+2
#     print(x)

# x=2
# n=8987978
# for i in range(2,8,2):
#     if n%100>50:
#         x=x+5
#         a=(n%100)       
#         n=n//10
#     else:
#         x=x+3
#         n=n//100
#     print(n)
#     print(x)
# print(n+x)


# for n in range(1,51,1):
#     if n%2==0:
#         print(n)


# for n in range(1,101,1):
#     if n%3==0 and n%5==0:
#         print(n)
#optimized way
# for n in range(15,101,15):
#     if n%3==0 and n%5==0:
#         print(n)

# 15
# 30
# 45
# 60
# 75
# 90

# sum=0
# for i in range(1,51,1):
#     sum=sum+i
# print("total sum is:", sum)

# 1275

#factorial of number

# num=int(input("Enter a number: "))
# facto=1
# for i in range(1,num+1,1):
#     facto=facto*i
# print("Factorial of", num, "is:", facto)


# num=int(input("Enter a number: "))
# if num%1==0 and num%num==0 and num%2!=0 and num%3!=0 and num%5!=0 and num%7!=0:
#     print(num, "is a prime number")
# else:
#     print(num, "is not a prime number")


#
# str=input("Enter a string:")
# for i in range(0,len(str),2):
#     print(str[i],end='')

str=input("Enter Email ID:")
cnt1=0
cnt2=0
cnt3=0
for i in range(0,len(str)):
    if str[i].isalpha():
        cnt1=cnt1+1
    elif str[i].isdigit():
        cnt2=cnt2+1
    else:
        cnt3=cnt3+1

print(f"Number of alphabets:{cnt1}")
print(f"Number of numbers:{cnt2}")
print(f"Number of special chars:{cnt3}")



