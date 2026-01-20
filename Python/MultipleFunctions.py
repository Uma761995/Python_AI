class multiplefunctions():
    def OddEven():
        num=int(input("Enter the number:"))
        if((num%2)==1):
            print("Odd Number")
            message="Odd Number"
        else:
            print("Even Number")
            message="Even Number"
        return message
    def BMI():
        BMI=int(input("Enter the BMI index:"))
        if(BMI<18.5):
            print("Underweight")
            message="Underweight"
        elif(BMI<25):
            print("Normal")
            message="Normal"
        elif(BMI<39.9):
            print("Very Overweight")
            message="Very Overweight"
        else:
            print("Obese")
            message="obese"
        return message