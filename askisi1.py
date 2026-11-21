subsets = set()
N = 4
for i in range(1, N + 1):
    for z in range(i + 1, N + 1):
        subsets.add(frozenset({i, z}))
print(subsets)