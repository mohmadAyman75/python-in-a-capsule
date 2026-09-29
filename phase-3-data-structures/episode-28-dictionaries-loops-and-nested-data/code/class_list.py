class_list = [["Mohamed", 18, 3.0], ["Yara", 19, 3.6], ["Omar", 20, 2.9]]
class_list.append(["Mohsen", 20, 2.5])
for name, age, gpa in class_list:
    print(f"{name:<8}{age:>3}{gpa:>5}")
print("Omar's GPA:", class_list[2][2])
