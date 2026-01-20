class MultipleFunctions():
    def Subfields():
        print("Sub-fields in AI are:")
        lists=["Machine Learning","Neural Networks","Vision","Robotics","Speech Processing","Natural Language Processing"]
        for subfields in lists:
            print(subfields)
            
    def  OddEven():
        num=int(input("Enter a Number:"))
        if((num%2)==0):
            print(num,"is Even Number")
        else:
            print(num,"is Odd Number")
            
    def Eligible():
        gender=input("Your Gender:")
        age=int(input("Your Age:"))
        if(gender=="Male"):
            if(age<21):
                print("NOT ELIGIBLE")
            else:
                print("ELIGIBLE")
        elif(gender=="Female"):
            if(age<18):
                print("NOT ELIGIBLE")
            else:
                print("ELIGIBLE")
        else:
            print("INVALID")

    def Percentage():
        s1=int(input("Subject1="))
        s2=int(input("Subject2="))
        s3=int(input("Subject3="))
        s4=int(input("Subject4="))
        s5=int(input("Subject5="))
        T=s1+s2+s3+s4+s5
        print("Total=",T)
        P=(T/500)*100
        print("Percentage=",P)

    def triangle():
        h=int(input("Height:"))
        b=int(input("Breadth:"))
        Formula="(height*breadth)/2"
        print("Area Formula:",Formula)
        f=(h*b)/2
        print("Area of Triangle:",f)
        h1=int(input("Height1:"))
        h2=int(input("Height2:"))
        b1=int(input("Breadth:"))
        Formula1="height1+height2+breadth"
        print("Perimeter Formula:",Formula1)
        f1=h1+h2+b1
        print("Perimeter of Triangle:",f1)