#Given a list, count how many times the direction of consecutive numbers changes.

# input - numbers = [10, 20, 30, 15, 10, 25, 35]
# output - 2 

'''10 → 20  Increase
20 → 30  Increase
30 → 15  Decrease  ← Change 1
15 → 10  Decrease
10 → 25  Increase  ← Change 2
25 → 35  Increase'''


n = list(map(int,input("Enter a list of numbers : ").split()))

previous_dir = ""
count = 0

for i in range(1, len(n)):

    if n[i-1] < n[i]:
        cur_direction = "increasing"
    else:
        cur_direction = "decreasing"

    if previous_dir != "" and previous_dir != cur_direction:
        count += 1

    previous_dir = cur_direction

print(count)