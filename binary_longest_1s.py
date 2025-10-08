if __name__ == '__main__':
    n = int(input().strip())

    binary = format(n, 'b')
    
    result = len(max(binary.split('0')))
    print(result)