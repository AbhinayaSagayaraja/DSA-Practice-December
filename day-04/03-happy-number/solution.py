def next_number(number):
    total = 0

    while number > 0:
        digit = number % 10
        total += digit * digit
        number = number // 10

    return total


def is_happy(number):
    if number <= 0:
        return False

    slow = number
    fast = next_number(number)

    while fast != 1 and slow != fast:
        slow = next_number(slow)
        fast = next_number(next_number(fast))

    return fast == 1


print("19 is happy:", is_happy(19))
print("2 is happy:", is_happy(2))
print("1 is happy:", is_happy(1))
