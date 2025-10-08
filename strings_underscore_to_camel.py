def manipulate_string(sample_string):
    arr = list(sample_string)

    for index, value in enumerate(arr):
        if value == '_':
            # arr.pop(index)
            next_index = index + 1
            next = arr[next_index]
            camel = str.upper(next)
            arr.pop(next_index)
            arr.insert(next_index, camel)
            arr.pop(index)
    result = "".join(arr)
    return result

if __name__ == '__main__':
    a = "example_string_here"

    b = manipulate_string(a)

    print(b)