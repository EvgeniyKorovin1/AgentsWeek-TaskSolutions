from collections import deque

n, m = map(int, input().split())

items = []
for color in range(n):
    values = list(map(int, input().split()))
    for value in values:
        items.append((value, color))

items.sort()

total = len(items)

cnt = [0] * n
covered = 0
left = 0
best_diff = 10**20

for right in range(total):
    value_r, color_r = items[right]

    if cnt[color_r] == 0:
        covered += 1
    cnt[color_r] += 1

    while covered == n:
        value_l, color_l = items[left]
        best_diff = min(best_diff, value_r - value_l)

        cnt[color_l] -= 1
        if cnt[color_l] == 0:
            covered -= 1
        left += 1

queues = [deque() for _ in range(n)]
left = 0
covered = 0
current_sum = 0

best_sum = 10**30
best_l = -1
best_r = -1

for right in range(total):
    value_r, color_r = items[right]
    q = queues[color_r]

    if not q:
        covered += 1
        current_sum += value_r

    q.append(value_r)

    while items[right][0] - items[left][0] > best_diff:
        value_l, color_l = items[left]
        ql = queues[color_l]

        old_min = ql[0]
        ql.popleft()

        if not ql:
            covered -= 1
            current_sum -= old_min
        else:
            new_min = ql[0]
            current_sum += new_min - old_min

        left += 1

    if covered == n:
        if current_sum < best_sum:
            best_sum = current_sum
            best_l = left
            best_r = right

chosen = [-1] * n

for i in range(best_l, best_r + 1):
    value, color = items[i]
    if chosen[color] == -1:
        chosen[color] = value

chosen.sort()
print(*chosen)