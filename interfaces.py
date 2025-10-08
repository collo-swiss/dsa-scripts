class AdvancedArithmetic(object):
    def divisorSum(n):
        raise NotImplementedError

class Calculator(AdvancedArithmetic):
    def divisorSum(self, n):
        sum = 0
        for each in range(1, n+1):
            if n % each == 0:
                print("number: {} is a divisor of {}, current sum: {}".format(each, n, sum))
                sum += each
        return sum


# n = int(input())
n = 6
my_calculator = Calculator()
s = my_calculator.divisorSum(n)
print("I implemented: " + type(my_calculator).__bases__[0].__name__)
print(s)