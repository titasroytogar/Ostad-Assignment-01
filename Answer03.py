# Q3: Sum numbers from 1 to 100 that are multiples of 3 or 5
# Skip numbers that are also multiples of 15
# Stop (break) when total exceeds 2000

total = 0  # to store sum

for num in range(1, 101):  # numbers from 1 to 100
    # Skip numbers that are multiples of 15
    if num % 15 == 0:
        continue

    # Add numbers that are multiples of 3 or 5
    if num % 3 == 0 or num % 5 == 0:
        total += num

    # Stop when total exceeds 2000
    if total > 2000:
        print(f"Sum exceeded 2000 at number {num}.")
        break

print(f"Final total: {total}")
 
