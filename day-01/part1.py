import heapq

def main():
    ids: list[int] = []
    with open("day-01/input.txt", 'r') as f:
        for line in f.readlines():
            ids.append(int(line.strip()))

    freqs: dict[int, int] = {}
    for id in ids:
        freqs[id] = freqs[id] + 1 if freqs.get(id) else 1

    max_heap = []
    heapq.heapify_max(max_heap)

    for id, count in freqs.items():
        heapq.heappush_max(max_heap, (count, id))

    best_three = [heapq.heappop_max(max_heap) for _ in range(3)]

    mult = 1
    for i in range(3):
        mult *= best_three[i][1]
    print(mult)

if __name__ == "__main__":
    main()