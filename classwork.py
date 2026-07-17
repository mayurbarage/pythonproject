## if else -- for loops -- while loops

#ebil

# unit=int(input("Enter the unit consumed: "))

# if unit<=100:
#     print("No charge")
# elif unit>100 and unit<=300:
#     charge=(unit-100)*10
#     print(f"Total charge: {charge}")
# elif unit>300 and unit<=400:
#     charge=(unit-300)*12+(unit-100)*10
#     print(f"Total charge: {charge}")
# elif unit>400:
#    # charge=(unit-400)*15+(unit-300)*12+(unit-100)*10
#     charge=unit*15
#     print(f"Total charge: {charge}")


#fibonacci series
# n=int(input("Enter a number: "))
# a=0
# b=1
# for i in range(1,n+1):
#     print(a,end=" ")
#     sum=a+b
#     a=b
#     b=sum


#marks if else

# marks1 = int(input("Enter sub1 marks: "))
# print(f"Subject 1 marks: {marks1}")
# marks2 = int(input("Enter sub2 marks: "))
# print(f"Subject 2 marks: {marks2}") 
# marks3 = int(input("Enter sub3 marks: "))
# print(f"Subject 3 marks: {marks3}")
# marks4 = int(input("Enter sub4 marks: "))
# print(f"Subject 4 marks: {marks4}")
# marks5 = int(input("Enter sub5 marks: "))
# print(f"Subject 5 marks: {marks5}")

# print("Calculating total marks and percentage...")
# total_marks = marks1 + marks2 + marks3 + marks4 + marks5
# percentage = (total_marks / 500) * 100
# print(f"Total Marks: {total_marks}")
# print(f"Percentage: {percentage}%")

# if percentage > 90:
#     print("Grade: 0")
# elif percentage > 85 and percentage <= 90:
#     print("Grade: A+")
# elif percentage > 80 and percentage <= 85:
#     print("Grade: A")
# elif percentage > 70 and percentage <= 80:
#     print("Grade: B+")
# elif percentage > 60 and percentage <= 70:
#     print("Grade: B")
# elif percentage > 50 and percentage <= 60:
#     print("Grade: C")
# elif percentage >= 40 and percentage <= 50:
#     print("Grade: D")
# else:
#     print("Study well next time!!!")


#perfect number

# num=int(input("Enter a number: "))
# sum=0
# for i in range(1,num):
#     if num%i==0:
#         sum=sum+i
#     print(sum)
# if num==sum:
#     print(f"{num} is a perfect number")
# else:
#     print(f"{num} is not a perfect number")


# num=int(input("Enter a number: "))
# sum=0
# for i in range(1,num//2+1):
#     if num%i==0:
#         sum=sum+i
# if num==sum:
#     print(f"{num} is a perfect number")
# else:
#     print(f"{num} is not a perfect number")    


#wap to sum of perfect squares

# sum=0
# lim=150
# for i in range(1,151):
#     sq=(i*i)%i
#     if sq==0 and (i*i)<=lim:
#         sum=sum+(i*i)
# print(f"Sum of perfect squares from 1 to 150 is: {sum}")

# wap to 
# x=8
# n=9878
# i=0
# while n>100 and i<3: 
#     n=n//10    
#     i=i+1      
#     print(n+i,end=" ")  

#ans- 988 100

#wap to check prime number

num=int(input("Enter a number: "))
if num>1:
    for i in range(2,num):
        if num%i==0:
            print(f"{num} is not a prime number")
            break
    else:
        print(f"{num} is a prime number")
else:
    print(f"{num} is not a prime number")

#if elif else

# n=788678
# x=5
# y=8
# if n%100>(x*y)+50 or (n%100)%2==0 and n%5==0:
#     x=x+5
#     y=x+y
#     print(x)
#     print(y)
# elif x%3==0:
#     print(x+5)
#     print(y+5)
# elif n%2==0 and (x+y)%3!=0:
#     print(x+y+5)
#     x=x+2
#     y=x+y+2
# else:
#     print(x+y-2)
# if (y-x)%2==0:
#     print("Success")


#wap to find the sum of digits of a number.

# num=int(input("Enter a number: "))
# sum=0
# while num>0:
#     digit=num%10           #extraction
#     sum=sum+(digit)
#     num=num//10            #reduction
# print(f"Sum of digits is: {sum}")


# # wap armostrong number
# num=int(input("Enter a number: "))
# hold=num
# val=hold
# sum=0
# i=0
# while num>0:
#     digit=num%10           #extraction
#     i=i+1
#     num=num//10            #reduction
# while hold>0:
#     digit=hold%10          #extraction
#     sum=sum+(digit**i)
#     hold=hold//10          #reduction
# if sum==val:
#     print(f"{val} is an armstrong number of {i} digits")
# else:
#     print(sum)

# WAP to print the digits of a number in reverse order. <--- this is not correct way
# num=int(input("Enter a number: "))
# while num>0:
#     digit=num%10           #extraction
#     print(digit,end=" ")
#     num=num//10            #reduction

# WAP to print number in reverse order.
# num=int(input("Enter a number: "))
# rev=0
# while num>0:
#     digit=num%10           #extraction
#     rev=rev*10+digit      #construction <- Why 10 because we are building the reversed number digit by digit and 10 is the base of our number system. By multiplying the current reversed number by 10, we shift its digits to the left, making space for the new digit to be added at the units place.
#     num=num//10            #reduction
# print(f"Reverse of the number is: {rev}")


# WAP to check whether a number is palindrome or not.
# num=int(input("Enter a number: "))
# num1=num
# rev=0
# while num1:
#     digit=num1%10           #extraction
#     rev=rev*10+digit      #construction <- Why 10 because we are building the reversed number digit by digit and 10 is the base of our number system. By multiplying the current reversed number by 10, we shift its digits to the left, making space for the new digit to be added at the units place.
#     num1=num1//10            #reduction
# if rev==num:
#     print(f"{num} is a palindrome number")
# else:
#     print(f"{num} is not a palindrome number")


# # WAP to check whether a number is strong number or not. A strong number is a number such that the sum of the factorial of its digits is equal to the number itself. For example, 145 is a strong number because 1! + 4! + 5! = 145.
# num=int(input("Enter a number: "))
# num1=num
# sum=0
# while num1>0:
#     digit=num1%10           #extraction
#     i=1
#     for j in range(1,digit+1):      <-- logic to calculate factorial of digit
#         i=i*j
#     sum=sum+i
#     num1=num1//10            #reduction
# if sum==num:
#     print(f"{num} is a strong number")


# WAP to check whether a number is automorphic number or not. An automorphic number is a number whose square ends with the same digits as the number itself. For example, 25 is an automorphic number because 25^2 = 625, which ends with 25.
# num=int(input("Enter a number: "))
# i=0
# squ=num**2
# num1=num
# while num1>0:
#     digit=num1%10           #extraction
#     i=i+1
#     num1=num1//10            #reduction
# if num==squ%(10**i): #<-- logic to check if the last i digits of the square of the number are equal to the number itself
#     print(f"{num} is an automorphic number")
# else:
#     print(f"{num} is not an automorphic number")    



