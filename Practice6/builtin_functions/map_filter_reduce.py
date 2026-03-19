from functools import reduce

nums = [1, 2, 3, 4, 5, 6]

m = list(map(lambda x: x * 2, nums))
print("map:", m)

f = list(filter(lambda x: x % 2 == 0, nums))
print("filter:", f)

r = reduce(lambda a, b: a + b, nums)
print("reduce:", r)

print("len:", len(nums))
print("sum:", sum(nums))
print("min:", min(nums))
print("max:", max(nums))
print("sorted:", sorted(nums, reverse=True))
