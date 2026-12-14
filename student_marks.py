# Accept marks for three subjects
mark1 = float(input("Enter marks for Subject 1: "))
mark2 = float(input("Enter marks for Subject 2: "))
mark3 = float(input("Enter marks for Subject 3: "))

# Calculate total marks
total = mark1 + mark2 + mark3

# Calculate average marks
average = total / 3

# Assign grade
if average >= 80:
    grade = "A"
elif average >= 60:
    grade = "B"
else:
    grade = "C"

# Display results
print("\n----- STUDENT RESULT -----")
print("Total Marks:", total)
print("Average Marks:", average)
print("Grade:", grade)
