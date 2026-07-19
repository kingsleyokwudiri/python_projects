employee_file = open("employees", "r")
# .read() displays all the information in the file
# .readline() displays only a single line
print(employee_file.readline())
print(employee_file.readline())

employee_file.close()