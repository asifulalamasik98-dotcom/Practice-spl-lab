print("1.Simple Python Calculator!")
print("2.BMI Calculator!")
n = int(input())
if n==1:
    print("****Simple Calculator****")
    num1 = float(input("Enter first Number:"))
    num2 = float(input("Enter second Number: "))
    oparetor = input("Enter oparetor(+,-,*,/): ")
    if oparetor =='+':
        result = num1+num2
        print("Result = ",result)
    elif oparetor == '-':
        result = num1 - num2
        print("Result = ",result)
    elif oparetor == '*':
        result = num1*num2
        print("Result = ",result)
    elif oparetor == '/' and num2!=0:
        result = num1/num2
        print("Result = ",result)
    else:
        print("Invalid Inputs");
elif n==2:
    print("****BMI Calculator****")
    weight = float(input("Enter your weight: "))
    height = float(input("Enter your height in meter: "))
    bmi = weight/(height**2)
    print("Your BMI is: ",bmi)
    if bmi <18.5:
        print("Underweight!")
    elif bmi >18.5 and bmi<24.9:
        print("Normalweight!")
    elif bmi>25 and bmi <29.9:
        print("Overweight!")
    else:
        print("Obesity!")
