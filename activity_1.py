student_data = {
    "id1" : {"name": "Ali", "class": "8", "subject_interogation": "CS, math, physics"},
    "id2" : {"name": "Ahmed", "class": "8", "subject_interogation": "CS, english, chemistry"},
    "id3" : {"name": "Adullah", "class": "8", "subject_interogation": "english, math, Urdu"},
    "id1" : {"name": "ALi", "class": "8", "subject_interogation": "CS, math, physics"} ,      
}

result = {}
seen_keys = []

for student_id, details in student_data.items():
    unique_key = (details["name"], details["class"], details["subject_interogation"])

    if unique_key not in seen_keys:
        seen_keys.append(unique_key)
        result[student_id] = details

for k, v in result.items():
    print(k, ":", v)