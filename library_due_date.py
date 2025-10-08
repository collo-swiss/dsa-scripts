from datetime import datetime
# Enter your code here. Read input from STDIN. Print output to STDOUT
# def __name__ == '__main__':
# date_returned = input()
date_returned = '24 12 1898'
d1, m1, y1 = date_returned.split(' ')

# date_due = input()
date_due = '18 9 1898'
d2, m2, y2 = date_due.split(' ')
try:
    try:
        datetime_returned = datetime.strptime('{}-{}-{}'.format(d1, m1, y1), "%d-%m-%Y")
    except:
        datetime_returned = datetime.strptime('{}-{}-{}'.format(d1, m1, y1), "%d-%m-%y")
except:
    returned_date = '0{}-0{}-000{}'.format(d1, m1, y1)
    datetime_returned = datetime.strptime(returned_date, "%d-%m-%Y")

try:
    try:
        datetime_due = datetime.strptime('{}-{}-{}'.format(d2, m2, y2), "%d-%m-%Y")
    except:
        datetime_due = datetime.strptime('{}-{}-{}'.format(d2, m2, y2), "%d-%m-%y")
except:
    due_date = '0{}-0{}-000{}'.format(d2, m2, y2)
    datetime_due = datetime.strptime(due_date, "%d-%m-%Y")

# Handle year is past
if y1 > y2:
    fine = 10000
    print(fine)
elif y1 == y2:
    if int(m1) > int(m2):
        fine = 500
        months = int(m1) - int(m2)
        final_fine = fine * months
        print(final_fine)
    elif m1 == m2:
        if d1 > d2:
            fine = 15
            days = (datetime_returned - datetime_due).days
            final_fine = fine * days
            print(final_fine)
        else:
            fine = 0
            print(fine)
    else:
        fine = 0
        print(fine)
else:
    fine = 0
    print(fine)