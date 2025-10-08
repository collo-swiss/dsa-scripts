# Enter your code here. Read input from STDIN. Print output to STDOUT

n = int(input())
phone_book = {}

for i in range(n):
    person = input()
    name, number = person.split(' ')
    phone_book[name] = number

while True:
    try:
        query = input()
    except:
        break
    response = phone_book.get(query)
    if response:
        print("{}={}".format(query, response))
        continue
    else:
        print("Not found")
        continue