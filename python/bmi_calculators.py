# BMI calculators

def bmi() :
    print("Welcome to BMI calculator (Body mass index )")

    while True :
        height = float(input("Enter the height : "))
        weight = float(input("Enter the weight : "))

        if height>0 and weight>0 :  
            height = height / 100
            bmi = weight / (height**2)
            print("your BMI is ",round(bmi,2))
            if bmi < 18.5 :
                print("your are under weight")
            elif bmi < 25 :
                print("your are normal weight")
            elif bmi < 30 :
                    print("your are over weight ")
            else :
                    print("your are obese")
        else :
            print("enter the valide input")

bmi()

        