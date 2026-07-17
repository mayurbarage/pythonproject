#1. WAP to print the sum of the alternate odd numbers from 1 to 50.
sum=0
for i in range(1,51,4):       # skip by 4 for alternate odd numbers
    if i%2!=0:
        sum=sum+i
print("Sum of alternate odd numbers from 1 to 50 is:", sum)



#2. Create a program that checks if a given year is a leap year. A leap year is either divisible by 4 but not by 100, or it is divisible by 400.
yr = int(input("Enter a year: "))
if (yr % 4 == 0 and yr % 100 != 0) or (yr % 400 == 0):
    print(yr, "is a leap year.")
else:
    print(yr, "is not a leap year.")



#3. Write a program that calculates the cost of admission to a zoo based on age.
age=int(input("provide your age: "))
if age < 3:
    print("Entry is free")
elif age >= 3 and age <= 12:
    print("Entry fee is $10")
elif age >=13 and age <= 60:
    print("Entry fee is $15")
else:
    print("Entry fee is $12")



#4. Century and Century Leap year
yr = int(input("Enter a year: "))
if (yr % 100 == 0) and (yr % 400 == 0):
    print(yr, "is century leap year.")
elif (yr % 100 == 0) and (yr % 400 != 0):
    print(yr, "is a century year.")
else:
    print(yr, "is not a century year.")



#5. categorize the temperature as freezing, cold, moderate, or hot based on the input temperature.
temp = float(input("What is current Temperature:"))
if temp < 0:
    print("Freezing temperature")
elif temp >= 0 and temp < 10:
    print("Cold temperature")
elif temp >= 10 and temp < 25:
    print("Moderate temperature")
else:
    print("Hot temperature")



#6. Write a program that takes a non-zero positive number as input and prints multiplication table up to 20 meaning
num = int(input("Enter a non zero positive number: "))
if num <= 0:
    print("Invalid input. Please enter a non-zero positive number.")
else:
    mul = 0
    for i in range(1, 21):
        mul = num * i
        print(mul, end=" ")



#7.Write a program that takes the user's age as input and categorizes them as a child, teenager, adult, or senior. Additionally, check if the user is eligible to vote (age 18 and above).
age = int(input("Enter your age: "))
if age < 12:
    print("category: child")
    print("you are not eligible to vote")    
elif age >= 12 and age < 18:
    print("category: teenager")
    print("you are not eligible to vote")    
elif age >= 18 and age < 60:
    print("category: adult")
    print("you are eligible to vote")
else:
    print("category: senior citizen")
    print("you are eligible to vote")



#8. WAP that takes three numbers as input and checks if they form a valid triangle. If valid, determine if it's an equilateral, isosceles, or scalene triangle.
a = int(input("Enter first number: "))
b = int(input("Enter second number: ")) 
c = int(input("Enter third number: "))
if a + b > c and a + c > b and b + c > a:
    print("The numbers can form a triangle.")
    if a == b and b == c:
        print("The triangle is equilateral.")  
    elif a == b or b == c or a == c:
        print("The triangle is isosceles.")
    else:
        print("The triangle is scalene.")
else:
    print("The numbers cannot form a triangle.") 



#9. Take input and calculate the tax amount based on salary bracket.
ctc = float(input("Enter your CTC: "))
tax = 0
if ctc <= 10000:
    tax = (ctc * 5) / 100
elif ctc > 10000 and ctc <= 50000:
    tax = (ctc * 10) / 100
else:
    tax = (ctc * 20) / 100

print("Your tax amount is:", tax)



#10. WAP that checks if a given number is divisible by both 3 and 5, or only by 3 or 5.
num = int(input("Enter a non zero positive number: "))
if num % 3 == 0 and num % 5 == 0:
    print("The number is divisible by both 3 and 5.")
elif num % 3 == 0:
    print("The number is divisible by 3.")  
elif num % 5 == 0:
    print("The number is divisible by 5.")
else:
    print("The number is not divisible by 3 or 5.")
