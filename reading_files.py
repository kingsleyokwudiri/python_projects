with open("employees", "r") as employee_file:
    lines = employee_file.readlines()

# .read() displays all the information in the file
# .readline() displays only a single line
# .readlines() displays all the information as a list
# can use the index of a line of the information in the list to return it
print(lines[2])

for employee in lines:
    print(employee, end="")