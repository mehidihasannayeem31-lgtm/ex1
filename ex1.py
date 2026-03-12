hours = input("Enter your hours:")
hr=float(hours)
rate = input("Enter your rate:")
pr=float(rate)

#pay per hour 10.50 if they do less than 40;
if hr <= 40:
    reg_pay = hr*pr

#pay overtime per hour into 1.5 per rate if more than 40 hours;

else:
    reg_pay= 40*pr
    over_pay= (hr-40)*(pr*1.5)
    pay= reg_pay + over_pay

print("Pay:" , pay)