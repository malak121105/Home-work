# assignment 1 dictionaries
# cant remake the students dict so i just keep changing it

students = {
    "Ali": {"math": 85, "english": 78, "science": 92},
    "Sara": {"math": 90, "english": 88, "science": 95, "history": 82},
    "Lina": {},
    "Ziad": {"math": 55, "english": 60, "history": 58},
    "Nour": {"science": 80, "history": 77},
    "Huda": {"math": 40, "english": 45},
}

# task 1
print("Task 1 - students and subjects")
for n in students:
    row = students[n]
    # strip out status later if its there (not yet but doesnt hurt)
    out = {}
    for key in row:
        if key != "status":
            out[key] = row[key]
    if out == {}:
        print(n, "-> No subjects")
    else:
        print(n, "->", out)
print()

# task 2
averages = {}
for n in students:
    row = students[n]
    subj_keys = [x for x in row if x != "status"]
    if len(subj_keys) == 0:
        averages[n] = 0
    else:
        sm = 0
        for x in subj_keys:
            sm = sm + row[x]
        averages[n] = sm / len(subj_keys)

print("Task 2 - averages")
print(averages)
print()

# task 3 - add passed / failed
for n in students:
    if averages[n] >= 70:
        students[n]["status"] = "Passed"
    else:
        students[n]["status"] = "Failed"

print("Task 3 - students + status")
print(students)
print()

# task 4
passed_list = []
for n in students:
    if students[n]["status"] == "Passed":
        passed_list.append(n)

less_than_2 = []
for n in students:
    c = 0
    for k in students[n]:
        if k == "status":
            continue
        c += 1
    if c < 2:
        less_than_2.append(n)

print("Task 4 - two lists")
print("Passed:", passed_list)
print("Less than 2 subjects:", less_than_2)
print()

# task 5 history
for n in students:
    info = students[n]
    how_many = 0
    for k in info:
        if k != "status":
            how_many += 1
    if how_many >= 1:
        if "history" not in info:
            info["history"] = 80

print("Task 5 - history=80 where missing")
print(students)
print()

# task 6
print("Task 6 - highest grade (skip no subjects)")
for n in students:
    info = students[n]
    grades_only = {}
    for k in info:
        if k != "status":
            grades_only[k] = info[k]
    if len(grades_only) == 0:
        pass  # skip
    else:
        best_subj = None
        best_num = -1
        for k in grades_only:
            if grades_only[k] > best_num:
                best_num = grades_only[k]
                best_subj = k
        print(n, "->", best_subj, "->", best_num)
print()

# task 7 - delete ppl w no subjects
to_del = []
for n in students:
    cnt = 0
    for k in students[n]:
        if k != "status":
            cnt += 1
    if cnt == 0:
        to_del.append(n)
for n in to_del:
    del students[n]

print("Task 7 - removed empty students")
print(students)
print()

# task 8
new_data = {
    "Ali": {"math": 95},
    "Ziad": {"math": 80, "english": 70},
    "Khaled": {"science": 85},
}

for person in new_data:
    if person not in students:
        students[person] = {}
    for sub in new_data[person]:
        students[person][sub] = new_data[person][sub]

print("Task 8 - after new_data")
print(students)
