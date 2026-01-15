import time
import tracemalloc
def phone_book():
    with open("input.txt", "r") as f:
        n = int(f.readline())
        book = {}
        with open("output.txt", "w") as out:
            for _ in range(n):
                line = f.readline().strip()
                if not line:
                    continue
                parts = line.split()
                cmd = parts[0]
                if cmd == "add":
                    number = parts[1]
                    name = parts[2]
                    book[number] = name
                elif cmd == "del":
                    number = parts[1]
                    if number in book:
                        del book[number]
                else:
                    number = parts[1]
                    if number in book:
                        out.write(book[number] + "\n")
                    else:
                        out.write("not found\n")
tracemalloc.start()
t1 = time.perf_counter()
phone_book()
t2 = time.perf_counter()
current, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
print("Время выполнения:", round(t2 - t1, 6), "сек")
print("Текущая память:", round(current / 1024, 2), "KB")
print("Пиковая память:", round(peak / 1024, 2), "KB")
