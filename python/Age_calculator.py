
# age calculator :


from datetime import date 
def age_cal() :
    
    print("==== welcome to age calculator ===")

    # getting the user input of birthday date :
    day = int(input("enter the birth date :"))
    month = int(input("enter the birth month :"))
    year = int(input("enter the birth year :"))
    
    

    birth_date = date(year,month,day)
    today = date.today()

# calculation birthday into age 

    if today < birth_date :
        print("Enter the valid of DOB")
    else :
        age = today.year - birth_date.year
        if (today.month ,today.day) < (birth_date.month ,birth_date.day) :
            age -= 1
        else :
            print("your age is ",age,"years")
age_cal()


        