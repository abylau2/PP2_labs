names = ["a", "b", "c"]
scores = [80, 90, 70]

print("enum:")
for i, n in enumerate(names, 1):
    print(i, n)

print("zip:")
for n, s in zip(names, scores):
    print(n, s)

x = "123"
print("types:")
print(int(x), float(x), str(123))

print("check:")
print(isinstance(x, str))
print(isinstance(names, list))
