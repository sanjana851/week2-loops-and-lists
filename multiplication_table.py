"""Task 1: Multiplication Table Using a For Loop."""

num = int(input("Enter a number: "))
limit = int(input("Print table up to (default 10): ") or 10)

print(f"\nMultiplication Table for {num}:")
for i in range(1, limit + 1):
    print(f"{num} x {i} = {num * i}")
