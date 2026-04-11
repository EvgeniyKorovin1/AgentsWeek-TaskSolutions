from itertools import accumulate

n, q = map(int, input().split())
a = list(map(int, input().split()))

diff_array = [0 for i in a]

for i in range(q):
    l, r = map(int, input().split())
    if r <= len(diff_array)-1:
      diff_array[r] -= 1
    diff_array[l-1] += 1

original_array = list(accumulate(diff_array))

a.sort()
original_array.sort()

max = 0
for i in range(len(a)):
  max += a[i] * original_array[i]

print(max)