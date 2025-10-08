def manipulate_array(array):
    result = []
    length = len(array)
    last = length -1
    for index in range(length):
        prev_ind = index - 1
        prev_val = array[prev_ind]
        if index == 0:
            prev_val = 0

        next_ind = index + 1
        try:
            next_val = array[next_ind]
        except:
            next_val = 0

        current_val = array[index]

        sum = prev_val + current_val + next_val
        print("index: {}, a: {}, b: {}, c: {}, sum: {}".format(index, prev_val, current_val, next_val, sum))
        result.append(sum)
    return result


if __name__ == '__main__':
    a = [4, 0, 1, -2, 3]

    b = manipulate_array(a)

    print(b)