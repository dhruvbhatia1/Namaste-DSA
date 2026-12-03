import math


def count_digits(n):
    """Count digits by removing the last digit repeatedly."""
    n = abs(n)

    # Zero has one digit, but the loop below would stop immediately.
    if n == 0:
        return 1

    count = 0
    while n > 0:
        # Removing the last digit costs one division and one loop iteration.
        n //= 10
        count += 1

    return count


def count_digits_using_log(n):
    """Count digits using the base-10 logarithm as a shortcut."""
    n = abs(n)

    # log10(0) is undefined, and log10(negative) is not a real number.
    if n == 0:
        return 1

    # log10(n) identifies the highest power of 10 in n.
    # For 213: floor(log10(213)) = 2, and 2 + 1 = 3 digits.
    return math.floor(math.log10(n)) + 1

def check_palindrome(n):
    """Return True when n reads the same from left to right and right to left."""
    if n < 0:
        return False

    original = n
    reverse = 0

    # Repeatedly move the last digit of n to the front of reverse.
    while n > 0:
        remainder = n % 10
        reverse = reverse * 10 + remainder
        n //= 10

    return reverse == original

def reverse_integer(n):
    """Reverse n and return 0 if it exceeds the signed 32-bit range."""
    sign = -1 if n < 0 else 1

    # 2^31 = 2147483648: positive limit is 2^31 - 1,
    # while negative numbers may reach -2^31.
    limit = (2 ** 31) if n < 0 else (2 ** 31 - 1)

    n = abs(n)
    reverse = 0

    while n > 0:
        digit = n % 10

        # Check before appending digit; this keeps reverse within its limit.
        if reverse > (limit - digit) // 10:
            return 0

        reverse = reverse * 10 + digit
        n //= 10

    return sign * reverse

print(count_digits(213))
print(count_digits_using_log(-2130))
print(check_palindrome(121))
print(check_palindrome(0))
print(reverse_integer(-321))