def generate_recommendation(row):

    actions = []

    if row.get("lost_units_negative", 0) > 0:
        actions.append("Increase reorder frequency")

    if row.get("overstock_flag", 0) == 1:
        actions.append("Reduce next replenishment quantity")

    if row.get("days_to_expiry", 999) <= 7:
        actions.append("Apply discount or transfer stock")

    if not actions:
        actions.append("Inventory level optimal")

    return ", ".join(actions)
