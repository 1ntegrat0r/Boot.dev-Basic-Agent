from functions.get_file_content import get_file_content

lst = []
test1 = "lorem.txt"
test2 = "main.py"
test3 = "pkg/calculator.py"
test4 = "/bin/cat"
test5 = "pkg/does_not_exist.py"

lst.append(test2)
lst.append(test3)
lst.append(test4)
lst.append(test5)

result = get_file_content("calculator", test1)
print(f"lorem.txt length: {len(result)}")
print(f"lorem.txt truncated: {'truncated' in result}")

for element in lst:
    message = get_file_content("calculator", element)
    print(message)
