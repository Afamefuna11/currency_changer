# Function to store and return exchange rates
def get_rates():
    rates = {
        "USD": 1.00,      # US Dollar (base currency)
        "EUR": 0.92,      # Euro
        "GBP": 0.78,      # British Pound
        "NGN": 1550.00,   # Nigerian Naira
        "JPY": 145.00     # Japanese Yen
    }
    return rates


# Function to convert currencies
def convert_currency(amount, from_currency, to_currency, rates):

    # Convert source currency to USD first
    usd_amount = amount / rates[from_currency]

    # Convert USD to target currency
    converted_amount = usd_amount * rates[to_currency]

    return converted_amount


# Function to display conversion
def display_conversion(amount, from_currency, to_currency, result):
    print(f"\n{amount:.2f} {from_currency} = {result:.2f} {to_currency}")


# Function for batch conversion
def batch_convert(amount, base_currency, rates):

    results = {}

    for currency in rates:
        if currency != base_currency:
            converted = convert_currency(
                amount,
                base_currency,
                currency,
                rates
            )

            results[currency] = converted

    return results


# Main Program
rates = get_rates()

print("===== CURRENCY CONVERTER =====")
print("Available currencies:", ", ".join(rates.keys()))

choice = input(
    "\nChoose conversion type "
    "(single/batch): "
).lower()

if choice == "single":

    amount = float(input("Enter amount: "))
    from_currency = input("From currency: ").upper()
    to_currency = input("To currency: ").upper()

    if from_currency in rates and to_currency in rates:

        result = convert_currency(
            amount,
            from_currency,
            to_currency,
            rates
        )

        display_conversion(
            amount,
            from_currency,
            to_currency,
            result
        )

    else:
        print("Invalid currency code.")

elif choice == "batch":

    amount = float(input("Enter amount: "))
    base_currency = input(
        "Base currency: "
    ).upper()

    if base_currency in rates:

        results = batch_convert(
            amount,
            base_currency,
            rates
        )

        print(
            f"\nBatch Conversion for "
            f"{amount:.2f} {base_currency}"
        )

        for currency, value in results.items():
            print(
                f"{currency}: "
                f"{value:.2f}"
            )

    else:
        print("Invalid currency code.")

else:
    print("Invalid option selected.")