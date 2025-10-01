# Get the temperature from the user
temperature = float(input("Enter the current temperature in Celsius: "))

# Ask if it will rain
rain = input("Will it rain today? (yes/no): ").lower()

print("\nBased on the weather of you should wear:")

# Recommendations based on temperature
if temperature > 25:
    print("- A t-shirt and shorts/light pants.")
elif temperature > 15:
    print("- A t-shirt and jeans or light trousers.")
    if rain == "yes":
        print("- Don't forget a li1ght jacket and umbrella!")
elif temperature > 5:
    print("- A jumper or light sweater with jeans.")
    if rain == "yes":
        print("- Wear a waterproof jacket and bring an umbrella!")
else:
    print("- A warm coat, a jumper, and gloves are in order.")
    if rain == "yes":
        print("- Definitely bring an umbrella and consider waterproof footwear!")

# Additional advice for very hot or very cold conditions
if temperature > 35:
    print("- Stay hydrated and seek shade if possible.")
elif temperature < 0:
    print("- This is very cold time, ensure you are wearing multiple layers and a very warm coat.")