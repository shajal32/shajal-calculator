student = {
    "name": "Shajal",
    "language": "Python",
    "level": "Beginner"
}

with open("my_info.txt", "w") as file:
    file.write(f"Name: {student['name']}\n")
    file.write(f"Learning: {student['language']}\n")

print("Data saved to my_info.txt successfully!")
