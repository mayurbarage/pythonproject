#WAP to take 2 numbers as input and print sum of all common digits
num1=int(input("Enter number 1: "))  #100
num2=int(input("Enter number 2: "))
hold=num2
sum=0
for i in range(0,len(str(num1))):
    digit1=num1%10
    # print(f"first is {digit1}")
    num2=hold
    for j in range(0,len(str(num2))):
        digit2=num2%10
        # print(f"second is {digit2}")
        if digit1==digit2:
            sum=sum+digit1+digit2
        # else:
        #     continue
        num2=num2//10
    num1=num1//10
print(f"Sum of common digit is = {sum}")
