def fact_head(n):
    if n == 0 or n == 1:
        return 1
    return n * fact_head(n - 1)  # recursive call first

print("Head Recursion Factorial:", fact_head(5))


def fact_tail(n, acc=1):  # acc = accumulator
    if n == 0 or n == 1:
        return acc
    return fact_tail(n - 1, acc * n)  # recursive call last

print("Tail Recursion Factorial:", fact_tail(5))
