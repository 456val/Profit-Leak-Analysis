def calculate_kpis(stock, expired, inventory):

    total_lost_revenue = (
        stock["lost_revenue_zero"].sum() +
        stock["lost_revenue_negative"].sum()
    )

    total_lost_units = (
        stock["lost_units_zero"].sum() +
        stock["lost_units_negative"].sum()
    )

    expired_loss = expired["financial_impact"].sum()

    overstock_units = inventory[
        inventory["overstock_flag"] == 1
    ]["overstock_risk"].sum()

    return total_lost_revenue, total_lost_units, expired_loss, overstock_units
