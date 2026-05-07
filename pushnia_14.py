BLUE = "\033[34m"
RED = "\033[31m"
GREEN = "\033[32m"
RESET = "\033[0m"

arr = [5, 3, -7, -8, 5, 0, 3, 1, -4, 1, 3, -6, 16, 9, 0, 6, 1, 8, 4, 4, -1, 1, 12, 13]

temp_arr = arr.copy()
max1 = max(temp_arr)
idx1 = temp_arr.index(max1)

temp_arr[idx1] = float('-inf')
max2 = max(temp_arr)
idx2 = temp_arr.index(max2)

start_idx = min(idx1, idx2)
end_idx = max(idx1, idx2)

output = []
even_count = 0

for i, val in enumerate(arr):
    if i == idx1 or i == idx2:
        output.append(f"{RED}{val}*{RESET}")
    elif start_idx < i < end_idx and val % 2 == 0:
        output.append(f"{GREEN}{val}!{RESET}")
        even_count += 1
    else:
        output.append(str(val))

print(f"{BLUE}Масив 24 елементів:{RESET}")
print(" ".join(output))
print(f"{BLUE}Кількість парних елементів між двома максимальними:{RESET} {even_count}")