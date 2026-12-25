def find_second_largest(a):
    largest = float("-inf")
    second_largest = float("-inf")
    for num in a:
        if largest < num:
            second_largest = largest
            largest = num
        elif (second_largest < num < largest):
            second_largest = num

    if (second_largest == float("-inf")):
        return None
    else:
        return second_largest

print(find_second_largest([40, 40, 25, 10]))
print(find_second_largest([10]))
print(find_second_largest([]))