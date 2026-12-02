n = 5
# Index 0 is unused; elements are numbered 1 through n.
smallest = [0] * (n + 1)


def make_set(i):
    smallest[i] = i


def find(i):
    return smallest[i]


def union(i, j):
    i_id = find(i)
    j_id = find(j)

    if i_id == j_id:
        return

    # Keep the smallest element as the representative of the merged set.
    m = min(i_id, j_id)

    # Relabel every member of both sets, not just the supplied elements.
    for k in range(1, n + 1):
        if smallest[k] == i_id or smallest[k] == j_id:
            smallest[k] = m


def main():
    # Initialize five separate sets
    for i in range(1, n + 1):
        make_set(i)

    print("Initially:", smallest)

    union(3, 4)
    print("Union(3,4):", smallest)

    union(3, 2)
    print("Union(3,2):", smallest)

    union(1, 4)
    print("Union(1,4):", smallest)

    print("Find(4):", find(4))
    print("Find(5):", find(5))


if __name__ == "__main__":
    main()
