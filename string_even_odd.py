# Enter your code here. Read input from STDIN. Print output to STDOUT

n = input()

for a in range(2):
    s = input()
    even = []
    odd = []
    for index, value in enumerate(s):
        if (index % 2 == 0):
            even.append(value)
        else:
            odd.append(value)
    even = ''.join(even)
    odd = ''.join(odd)
    print("{} {}".format(even, odd))