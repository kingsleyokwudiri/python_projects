# 4 to the power of 3
print(4**3)
# a function that will raise the first value to the
# power of the second value
def raise_to_power(base_num, pow_num):
    result = 1
    for index in range(pow_num):
        result = result * base_num
    return result

print((raise_to_power(3, 4)))
