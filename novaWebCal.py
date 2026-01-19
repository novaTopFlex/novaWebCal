import os
import sys
import calendar

year = int(sys.argv[1])
month = int(sys.argv[2])

with open('Calendar.html','w') as file:
	if month == 0:
		file.write(calendar.HTMLCalendar(firstweekday=6).formatyear(year))
	else:
		file.write(calendar.HTMLCalendar(firstweekday=6).formatmonth(year,month))

with open('Calendar.html','r') as file:
	print(file.read())
