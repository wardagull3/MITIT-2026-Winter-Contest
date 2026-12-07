import sys
import heapq
input = sys.stdin.readline
t = int(input())
answers = []
for _ in range(t):
    n, r, h = map(int, input().split())
    speed = []
    events = []
    for i in range(n):
        l, rr, s = map(int, input().split())
        speed.append((s))
        events.append((l, 1,i))
        events.append((rr, 0,i))
    events.append((0, 2, -1))
    events.append((r, 2, -1))
    events.sort()
    active = [False] * n
    heap = [(h, -1)]
    base_time = 0.0
    saved = [0.0] * n
    prev = 0
    i = 0
    while i < len(events):
        x = events[i][0]
        length = x - prev
        if length > 0:
            while heap and heap[0][1] != -1 and not active[heap[0][1]]:
                heapq.heappop(heap)
            first = heapq.heappop(heap)
            if first[1] == -1:
                base_time += length / h
                heapq.heappush(heap, first)
            else:
                v, camera = first
                base_time += length / v
                while heap and heap[0][1] != -1 and not active[heap[0][1]]:
                    heapq.heappop(heap)
                second = heap[0][0]
                if second > v:
                    saved[camera] += length * (1 / v - 1 / second)
                heapq.heappush(heap, first)
            while i < len(events) and events[i][0] == x:
                pos,typ, camera = events[i]
                if camera != -1:
                    if typ == 0:
                        active[camera] = False
                    elif typ == 1:
                        active[camera] = True
                        heapq.heappush(heap, (speed[camera], camera))
                i += 1
            prev = x
    answer = base_time - max(saved)
    answers.append(f"{answer:12f}")
print("\n".join(answers))
