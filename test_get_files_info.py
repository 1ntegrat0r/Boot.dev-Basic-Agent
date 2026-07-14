from functions.get_files_info import get_files_info

lst = []
test1 = "."
test2 = "pkg"
test3 = "/bin"
test4 = "../"

lst.append(test1)
lst.append(test2)
lst.append(test3)
lst.append(test4)

for element in lst:
    message = get_files_info("calculator", element)
    print(message)
