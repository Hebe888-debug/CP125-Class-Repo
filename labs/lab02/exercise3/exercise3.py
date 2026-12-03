
def get_rate_per_kg(destination):
    """
    Returns 5.0 for Domestic, 15.0 for International.
    """
    if destination == "Domestic":
        return 5.0
    elif destination == "International":
        return 15.0


def get_express_charge(is_express):
    """
    Returns 10.0 if is_express is True, otherwise 0.0.
    """
    if is_express == True:
        return 10.0
    else:
        return 0.0


def calculate_shipping_quote(weight, destination, is_express):
    """
    Calculates final quote: (weight * rate) + express_charge
    """
    rate = get_rate_per_kg(destination)
    express_charge = get_express_charge(is_express)

    total = (weight * rate) + express_charge

    return total

weight = float(input("Enter parcel weight (kg): "))
destination = input("Enter destination (Domestic/International): ")
express = input("Express delivery? (True/False): ")

quote = calculate_shipping_quote(weight, destination, express == "True")

print(f"Total shipping cost: RM{quote:.2f}")












