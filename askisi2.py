n = 3
subsets = set()
subsets.add(frozenset())
for i in range(1, n + 1):
    new_subset = set()
    for subset in subsets:
        nonfz = set(subset)
        nonfz.add(i)
        fz = frozenset(nonfz)
        new_subset.add(fz)
    subsets.update(new_subset)
print(subsets)