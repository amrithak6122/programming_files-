# python code for calculator

# initial function code
def calculator() :
    print("======= welcome to the calculator program ========")
    while True :

        # choice list to get a suggestion :
        print("------ select the choice from the following operations -------")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Power")
        print("6.exit")

        # choice input feild 
        choice = int(input("Enter the choice :"))

        # input feild for getting the num1 and num2 values from the user 
        num1 = float(input("Enter the number 1 :"))
        num2 = float(input("Enter the number 2 :"))

        
        # choice feild to excution of calculation according to the operation that have been selected :
        if choice == 1 :
            print("Result : ",num1 + num2)
        elif choice == 2 :
            print("Result :",num1 - num2)
        elif choice == 3 :
            print("Result :",num1 * num2)
        elif choice == 4 :
            print("Result :",num1 / num2 )
        elif choice == 5 :
            print("Result :",num1 ** num2)
        elif choice == 6:
            print("thank you for using the calculator ")
            break
        # other than (1 -6 choice ) the code breaks from the loop process :
        else :
            print("enter the vaild input")

        
calculator()   

