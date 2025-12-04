# mawiqlar3_0412

# 1-mashq
nums = [1, 2, 3, 4, 5]
result = list(map(lambda x: x**2, nums))
print(result)

# 2-mashq
a = [1, 2, 3]
b = [4, 5, 6]
result = list(map(lambda x, y: x + y, a, b))
print(result)


# 3-mashq
words = ["salom", "python", "map"]
result = list(map(lambda x: x.upper(), words))
print(result)

# 4-mashq
nums = [1, 2, 3, 4, 5, 6]
result = list(filter(lambda x: x % 2 == 0, nums))
print(result)



# 5-mashq
words = ["salom", "dasturlash", "map", "lambda", "talaba"]
result = list(filter(lambda x: len(x) > 5, words))
print(result)
