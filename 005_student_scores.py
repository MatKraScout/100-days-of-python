student_scores = [100, 124, 165, 173, 189, 169, 146]

# SUM
# print(sum(student_scores))
sum = 0
for score in student_scores:
    sum += score
print(sum)

# MAX

max_score = 0
for score in student_scores:
    if score > max_score:
        max_score = score
    
print(max_score)

# Gauß challange
total_number = 0
for number in range (1, 101):
    total_number += number
print(total_number)