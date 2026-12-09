 #PayCheck.py


"""This prorgram allows the user to input their number of hours worked
times their hourly rate, in which their pay is calculated"""

HoursWorked = float(input("How many hours did you work this week?"))

HourlyRate = float(input("What is your hourly rate?"))

OverTime = HourlyRate * 1.5

total1 = HourlyRate * HoursWorked


OvertimePay = (HoursWorked - 40) * OverTime


total2 = OvertimePay + (40 * HourlyRate)


if HoursWorked < 0:
    print("Error: You can not enter a negative number.") 
if HourlyRate < 0:
    print("Error: You can not enter a negative number.") 

if HourlyRate > 0:
    if HoursWorked > 0:

        if HoursWorked > 40:
            print("Your paycheck before deductions wil be:","$",total2)
        if HoursWorked < 40:
                print("Your paycheck before deductions will be:","$",total1)
