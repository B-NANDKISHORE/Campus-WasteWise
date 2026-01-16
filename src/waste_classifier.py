def classify_waste(item):
    item = item.lower()

    if "battery" in item or "electronics" in item:
        return "E-Waste"
    elif "pizza" in item or "food" in item or "leftover" in item:
        return "Wet Waste"
    elif "plastic" in item or "bottle" in item:
        return "Dry Waste"
    else:
        return "General Waste"
