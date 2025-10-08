# Enter your code here. Read input from STDIN. Print output to STDOUT
from math import sqrt
def check_prime(num):
    is_prime = 1

    for i in range(2, int(sqrt(num) + 1)):
        if (num % i == 0):
            is_prime = 0
            break
    if is_prime == 1:
        return True
    else:
        return False
        
    # if itr == 1:
    #     return True
    # if num % itr == 0:
    #     return False
    
    # if check_prime(num, itr-1) == False:
    #     return False
    
    # return True

if __name__ == '__main__':
    # n = int(input())
    T = [13]
    
    for each in T:
        # num = int(input())
        itr = int(sqrt(each)+1)
        match(each):
            case 1:
                print("Not prime")
            case 2:
                print("Prime")
            case _:
                is_prime = check_prime(each)

                if is_prime:
                    print("Prime")
                else:
                    print("Not prime")
