# dictionary of students
student_data = {
    "id1" :{"name" : "tanav", "class": 7, "subject_intergration": "english, math, french, science, hindi"},
    "id2" :{"name" : "rivaan", "class": 7, "subject_intergration": "english,math, french, science, hindi"},
    "id3"  :{"name" : "BOB", "class": 7, "subject_intergration": "english,math, french, science, hindi"},
    "id4"   :{"name" : "ROB", "class": 7, "subject_intergration": "english,math, french, science, hindi"},
    }
result = {}
seen_keys = [] #idc
for student_id, details in student_data.items():
    unique_id = (details["name"], details["class"],details["subject_intergeration"])
    if unique_id not in seen_keys:
        seen_keys.append(unique_id)
        result[student_id] = details
for k,v in result.items():
    print(k, ":", v)