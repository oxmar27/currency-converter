import requests

# Function to convert currency
def convert_currency(from_currency, to_currency, amount):

    # API URL
    url = f"https://open.er-api.com/v6/latest/{from_currency}"

    # Send request
    response = requests.get(url)

    # Convert response to JSON
    data = response.json()

    # Check if request was successful
    if data["result"] == "success":

        # Get exchange rate
        rate = data["rates"][to_currency.upper()]

        # Calculate converted amount
        converted_amount = amount * rate

        return converted_amount

    else:
        return None


# Loop
while True:

    print("\n=== Currency Converter ===")

    # User input
    from_currency = input("Enter from currency: ").upper()
    to_currency = input("Enter to currency: ").upper()
    amount = float(input("Enter amount: "))

    # Convert currency
    result = convert_currency(from_currency, to_currency, amount)

    # Print result
    if result:
        print(f"{amount} {from_currency} = {result:.2f} {to_currency}")
    else:
        print("Something went wrong!")

    # Ask user if they want to continue
    choice = input("\nDo you want to convert again? (yes/no): ").lower()

    # Stop loop
    if choice == "no":
        print("Goodbye 👋")
        break