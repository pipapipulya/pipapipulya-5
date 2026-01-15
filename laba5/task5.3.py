import time
import tracemalloc
from collections import deque


def process_packets(S, packets):
    buffer = deque()
    result = []

    for arrival, duration in packets:
        while buffer and buffer[0] <= arrival:
            buffer.popleft()

        if len(buffer) >= S:
            result.append(-1)
            continue

        if not buffer:
            start_time = arrival
        else:
            start_time = buffer[-1]

        finish_time = start_time + duration
        buffer.append(finish_time)
        result.append(start_time)

    return result


tracemalloc.start()
start_time = time.time()

with open("laba7/input.txt", "r") as f:
    data = f.read().strip().split()

S = int(data[0])
n = int(data[1])

packets = []
idx = 2
for _ in range(n):
    A = int(data[idx])
    P = int(data[idx + 1])
    packets.append((A, P))
    idx += 2

answers = process_packets(S, packets)

with open("laba7/output.txt", "w") as f:
    for ans in answers:
        f.write(str(ans) + "\n")

end_time = time.time()
current, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()

print(f"{end_time - start_time}")
print(f"{current / 1024}")
print(f"{peak / 1024}")

