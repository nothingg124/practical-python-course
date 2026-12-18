# mortgage.py
#
# Exercise 1.7

principal = 500000.0
rate = 0.05
payment = 2684.11
total_paid = 0.0
i = 1

extra_payment_start_month = 61
extra_payment_end_month = 61 + 48
extra_payment = 1000

while principal > 0:
    principal = principal * (1 + rate / 12) - payment
    if i >= extra_payment_start_month and i < extra_payment_end_month and principal > 0:
        principal -= extra_payment
        total_paid += extra_payment
    total_paid += payment
    print(f'{i:10} {round(total_paid,2):10} {round(principal,2):10}')
    i += 1

print("Total paid", total_paid)
print("Months", i-1)