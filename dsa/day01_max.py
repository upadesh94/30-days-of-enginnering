a = [10, 25, 8, 40, 15]
max_number = float("-inf")

if not a:
    print(None)
else:
    for number in a:
        if number > max_number:
            max_number = number

    print(max_number)