"""Task 2: Student Names and Marks Analysis Using Lists."""

names = []
marks = []

num_students = 10
for i in range(num_students):
    name = input(f"Enter name of student {i + 1}: ").strip()
    mark = float(input(f"Enter marks for {name}: "))
    names.append(name)
    marks.append(mark)

highest_mark = max(marks)
lowest_mark = min(marks)
average_mark = sum(marks) / len(marks)

toppers = [names[i] for i in range(num_students) if marks[i] == highest_mark]
lowest_scorers = [names[i] for i in range(num_students) if marks[i] == lowest_mark]
above_average_count = sum(1 for m in marks if m > average_mark)

print("\n--- Class Results ---")
print(f"Topper(s): {', '.join(toppers)} ({highest_mark})")
print(f"Lowest Scorer(s): {', '.join(lowest_scorers)} ({lowest_mark})")
print(f"Class Average: {average_mark:.2f}")
print(f"Students scoring above average: {above_average_count}")
