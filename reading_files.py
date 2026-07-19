employee_file = open("employees", "w")
# "r" for read, "a" for append, "w" for write
# .read() displays all the information in the file
# .readline() displays only a single line
# .readlines() displays all the information as a list
# can use the index of a line of the information in the list to return it

# for employee in employee_file.readlines():
#   print(employee)
# appends the string to the document
# employee_file.write("Toby - Human Resources")
employee_file.write("\nKelly - Customer Service")

# print(employee_file.readlines()[2])

employee_file.close()