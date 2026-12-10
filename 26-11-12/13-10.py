registered = {"ann", "bob", "cy", "dan"}
logs = [
    (" Python ", "Ann"),
    ("python", "BOB"),
    ("Data", "bob"),
    ("data", "Cy"),
    ("python", "ann"),
    ("data", "Eve"),
]

python_attendees = set()
data_attendees = set()

for raw_topic, raw_person in logs:

    topic = raw_topic.strip().lower()
    person = raw_person.strip().lower()

    if topic == "python":
        python_attendees.add(person)

    elif topic == "data":
        data_attendees.add(person)

attended = python_attendees | data_attendees
both_topics = python_attendees & data_attendees
exactly_one = python_attendees ^ data_attendees
absent = registered - attended
unexpected = attended - registered

print("Attended:", sorted(attended))
print("Both:", sorted(both_topics))
print("Exactly one:", sorted(exactly_one))
print("Absent:", sorted(absent))
print("Unexpected:", sorted(unexpected))
print("Unique visitors:", len(attended))