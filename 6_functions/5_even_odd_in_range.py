def sum_o(n):
    odd = 0
    if n == 0:
        return 0
    else:
        for i in range(1,n):
            if i % 2 != 0:
                odd = odd + i
    return odd

def sum_e(n):
    even = 0
    if n == 0:
        return 0
    else:
        for i in range(1,n):
            if i % 2 == 0:
                even = even + i
    return even;


def sum_eo(n, t):
    if t == "e":
        return sum_e(n)
    elif t == "o":
        return sum_o(n)

    return -1   # If you do not return a value from a function, it returns None


print(sum_eo(10, 'e'))
print(sum_eo(7, 'o'))

# if you do not return a value from a function