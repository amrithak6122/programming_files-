print("Unit Converter")

print("1. Kilometers to Meters")
print("2. Meters to Kilometers")
print("3. Kilograms to Grams")
print("4. Grams to Kilograms")
print("5. Centimeters to Meters")
print("6. Meters to Centimeters")
print("7. Liters to Milliliters")
print("8. Milliliters to Liters")

choice = input("Enter your choice (1-8): ")

value = float(input("Enter the value: "))

if choice == "1":
    print("Meters:", value * 1000)

elif choice == "2":
    print("Kilometers:", value / 1000)

elif choice == "3":
    print("Grams:", value * 1000)

elif choice == "4":
    print("Kilograms:", value / 1000)

elif choice == "5":
    print("Meters:", value / 100)

elif choice == "6":
    print("Centimeters:", value * 100)

elif choice == "7":
    print("Milliliters:", value * 1000)

elif choice == "8":
    print("Liters:", value / 1000)

else:
    print("Invalid choice")