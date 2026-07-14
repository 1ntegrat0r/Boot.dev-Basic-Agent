from functions.run_python_file import run_python_file

test = []

test1 = "main.py"
test2 = "main.py"
test3 = "tests.py"
test4 = "../main.py"
test5 = "nonexistent.py"
test6 = "lorem.txt"

test.append(test1)
test.append(test2)
test.append(test3)
test.append(test4)
test.append(test5)
test.append(test6)

ctr = 0
for ts in test:
    ctr += 1
    if ctr == 2:
        message = run_python_file("calculator", ts, ["3 + 5"])
    else:
        message = run_python_file("calculator", ts)
    print(message)

