"""
## Practice Question — Topic 6

Build a **Number Pattern Printer** that:
1. Asks the user for a number N (validate: must be between 1 and 20 using while loop)
2. Uses `for` + `range()` to print a descending triangle of numbers:
   - Row 1: N numbers  (N, N-1, N-2... 1)
   - Row 2: N-1 numbers (N, N-1... 2)
   - ... down to Row N: just N
3. After the triangle, use `continue` to print only numbers from 1 to N*2 that are NOT multiples of N
4. Stop (`break`) when you have printed 5 such non-multiples
"""

while True:
    number = int(input("Enter any integer between 1 and 20: "))
    if 1 <= number <= 20:
        break
    print("Invalid number")

print(f"\n{' Descending Triangle of Numbers ':=^50}")
for i in range(number):
    print("".join(map(str, range(number, i, -1))))

print(f"\n{f' Numbers from 1 to N*2 ({number * 2}) NOT Multiples of {number}':=^50}")
non_multiple = 0
for i in range(1, number * 2 + 1):
    if non_multiple == 5:
        print(f"\nExiting... {non_multiple} non-multiple processed!")
        break

    if i % number != 0:
        print(f"{i!r} is not a multiple of {number!r}")
        non_multiple += 1
        continue