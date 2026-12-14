import json
import os


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as fh:
        data = fh.read()
    # The input is plain decimal integers separated by single spaces and
    # newlines, so turning both separators into commas gives a JSON array
    # that the C scanner in json parses far faster than split + int.
    nums = json.loads(b"[" + data.translate(bytes.maketrans(b" \n", b",,"))[:-1] + b"]")
    n = nums[0]
    # Pack each edge into one int, weight in the high bits and the two
    # endpoints (each < 50000 < 2**16) below it, so sorting the packed
    # ints sorts by weight and is much faster than sorting tuples.
    it = iter(nums)
    next(it)
    next(it)
    edges = [w << 32 | u << 16 | v for u, v, w in zip(it, it, it)]
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    for e in edges:
        a = e >> 16 & 65535
        b = e & 65535
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        while parent[b] != b:
            parent[b] = parent[parent[b]]
            b = parent[b]
        if a != b:
            if size[a] < size[b]:
                a, b = b, a
            parent[b] = a
            size[a] += size[b]
            total += e >> 32
            taken += 1
            if taken == n - 1:
                break
    answer = total if taken == n - 1 else -1
    with open("/output/" + name[:-2] + "out", "w") as fh:
        fh.write(str(answer) + "\n")


main()
