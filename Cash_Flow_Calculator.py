initial_cost = float(input('Enter the initial cost: '))
first_cash_flow = float(input('Enter the first cash flow: '))
growth = float(input('Enter the growth rate: '))
discount_rate = float(input('Enter the discount rate: '))
# growth = 0.05          # cash flow grows 5% a year
# discount_rate = 0.10   # return you require
years = float(input('Enter the number of years: '))

total = -initial_cost
cash_flow = first_cash_flow

for year in range(1, int(years) + 1):
    present_value = cash_flow / (1 + discount_rate) ** year
    total += present_value
    print(f"Year {year}: cash {cash_flow:,.2f}, worth today {present_value:,.2f}")
    cash_flow *= 1 + growth

print(f"Net present value: {total:,.2f}")