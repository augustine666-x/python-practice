import streamlit as st


def calculate_flat_tax(annual_income: float, flat_rate_percent: float) -> float:
    if annual_income <= 0:
        return 0.0
    return annual_income * (flat_rate_percent / 100.0)


def calculate_progressive_tax(annual_income: float) -> float:
    """
    Beginner-friendly example of progressive slabs (for demo only):
      - 0% on the first 250,000
      - 5% on the next 250,000 (250,001 to 500,000)
      - 10% on the next 500,000 (500,001 to 1,000,000)
      - 20% on income above 1,000,000

    The slabs are just an example and should be customized for your region.
    """
    slabs = [
        (250000, 0.00),
        (250000, 0.05),
        (500000, 0.10),
    ]

    remaining = max(0.0, annual_income)
    tax = 0.0

    for slab_amount, rate in slabs:
        if remaining <= 0:
            break
        taxable_here = min(remaining, slab_amount)
        tax += taxable_here * rate
        remaining -= taxable_here

    # Above the listed slabs
    if remaining > 0:
        tax += remaining * 0.20

    return tax


def format_currency(value: float) -> str:
    return f"₹{value:,.2f}"  # Change the symbol if needed


def main() -> None:
    st.set_page_config(page_title="Employee Salary & Tax Calculator", page_icon="💼", layout="centered")

    st.title("💼 Employee Salary & Tax Calculator")
    st.caption("Beginner-friendly calculator with simple examples. Adjust slabs/rates as needed for your region.")

    with st.sidebar:
        st.header("Inputs")
        pay_period = st.radio("Salary Period", options=["Monthly", "Yearly"], index=0, horizontal=True)

        base_salary = st.number_input(
            "Basic Salary",
            min_value=0.0,
            value=30000.0,
            step=1000.0,
            help="Enter your salary before tax for the chosen period",
        )

        include_allowances = st.checkbox("Add allowances and deductions", value=False)

        allowances = 0.0
        deductions = 0.0
        if include_allowances:
            allowances = st.number_input("Allowances (per period)", min_value=0.0, value=0.0, step=500.0)
            deductions = st.number_input("Deductions (per period)", min_value=0.0, value=0.0, step=500.0)

        tax_mode = st.radio(
            "Tax Scheme",
            options=["No Tax", "Flat 5%", "Progressive (example slabs)"],
            index=2,
        )

    gross_per_period = base_salary + allowances
    taxable_per_period = max(0.0, gross_per_period - deductions)

    # Convert to annual for tax calculation simplicity
    multiplier_to_annual = 12 if pay_period == "Monthly" else 1
    annual_taxable_income = taxable_per_period * multiplier_to_annual

    if tax_mode == "No Tax":
        tax_annual = 0.0
    elif tax_mode == "Flat 5%":
        tax_annual = calculate_flat_tax(annual_taxable_income, 5.0)
    else:
        tax_annual = calculate_progressive_tax(annual_taxable_income)

    # Convert annual tax back to selected period
    tax_per_period = tax_annual / multiplier_to_annual
    net_per_period = gross_per_period - tax_per_period - deductions
    net_per_period = max(0.0, net_per_period)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric(label=f"Gross {pay_period}", value=format_currency(gross_per_period))
    with col2:
        st.metric(label=f"Tax {pay_period}", value=format_currency(tax_per_period))
    with col3:
        st.metric(label=f"Net {pay_period}", value=format_currency(net_per_period))

    st.divider()

    with st.expander("Annual Breakdown"):
        st.write(
            {
                "Annual Gross": format_currency(gross_per_period * multiplier_to_annual),
                "Annual Tax": format_currency(tax_annual),
                "Annual Net": format_currency(max(0.0, (gross_per_period * multiplier_to_annual) - tax_annual - (deductions * multiplier_to_annual))),
            }
        )

    st.info(
        "This is a basic educational example. Please update slabs/rates to match your local tax rules.",
        icon="ℹ️",
    )


if __name__ == "__main__":
    main()


