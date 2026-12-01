name = input("please enter your name: ")
working_hour = input("please enter your working hours: ")
working_hour = int(working_hour)

while working_hour < 0:
    working_hour = input("Your work hour cant be negative. try again: ")
    working_hour = int(working_hour)


payment_rate = input("please enter your hourly payment rate: ")
payment_rate = int(payment_rate)

while payment_rate < 1:
    payment_rate = input("your payment rate should be greater than zero. try again: ")
    payment_rate = int(payment_rate)



# caculating working hours

if working_hour > 40:
    overtime_hour = working_hour - 40
    regular_working_hour = 40
else:
    regular_working_hour = working_hour
    overtime_hour = 0



# calculating payments

regular_payment = regular_working_hour * payment_rate 
overtime_payment_rate = payment_rate * 1.5
overtime_payment = overtime_hour * overtime_payment_rate 



# calculating total salary

total_salary = regular_payment + overtime_payment



# output 

print(f"Employee : {name}")
print(f"Regular Hours : {regular_working_hour}")
print(f"Overtime Hours : {overtime_hour}")
print(f"Regular Payment : {regular_payment}")
print(f"Overtime Payment : {overtime_payment}")
print(f"Total Salary : {total_salary}")