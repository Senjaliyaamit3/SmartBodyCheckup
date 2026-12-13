
def calculate_bmi(weight, height):
    """
    weight: kg
    height: cm
    """
    if weight <= 0 or height <= 0:
        raise ValueError("Invalid body measurements")

    height_m = height / 100
    bmi = weight / (height_m ** 2)

    return round(bmi, 2)


def bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"

    elif bmi < 25:
        return "Normal"

    elif bmi < 30:
        return "Overweight"

    return "Obesity"
