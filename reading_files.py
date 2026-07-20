employee_file = open("employees", "r")
# .read() displays all the information in the file
# .readline() displays only a single line
# .readlines() displays all the information as a list
# can use the index of a line of the information in the list to return it
print(employee_file.readlines()[2])

for employee in employee_file.readlines():
  print(employee)


employee_file.close()