import json

file = open("student.json", "r")

data = json.load(file)

print("student details")
print("------------------")
print("name :", data["name"])
print("roll no :", data["roll_no"])
print("marks :", data["marks"])

file.close()