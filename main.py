from datetime import date, time, datetime
# calling of today
# function of date class
today = date.today()
now = datetime.now()
print("Today's date is", today)
print("\nCurrent date and time is", now)
print("\n Date components", today.year, today.month, today.day)