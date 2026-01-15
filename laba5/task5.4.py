import time
import tracemalloc


def build_heap(a):
    n = len(a)
    swaps = []

    def sift_down(i):
        while True:
            left = 2 * i + 1
            right = 2 * i + 2
            smallest = i

            if left < n and a[left] < a[smallest]:
                smallest = left
            if right < n and a[right] < a[smallest]:
                smallest = right

            if smallest == i:
                break

            a[i], a[smallest] = a[smallest], a[i]
            swaps.append((i, smallest))
            i = smallest

    for i in range(n // 2 - 1, -1, -1):
        sift_down(i)

    return swaps


tracemalloc.start()
start_time = time.time()

with open("laba7/input.txt", "r") as f:
    data = list(map(int, f.read().strip().split()))

n = data[0]
arr = data[1:]

swaps = build_heap(arr)

with open("laba7/output.txt", "w") as f:
    f.write(str(len(swaps)) + "\n")
    for i, j in swaps:
        f.write(f"{i} {j}\n")

end_time = time.time()
current, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()

print(end_time - start_time)
print(current / 1024)
print(peak / 1024)
