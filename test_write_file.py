from functions.write_file import write_file

test = []
content = []
test1 = "lorem.txt"
content1 = "wait, this isn't lorem ipsum"
test2 = "pkg/morelorem.txt"
content2 = "lorem ipsum dolor sit amet"
test3 = "/tmp/temp.txt"
content3 = "this should not be allowed"

test.append(test1)
test.append(test2)
test.append(test3)

content.append(content1)
content.append(content2)
content.append(content3)

for ts, ct in zip(test, content):
    message = write_file("calculator", ts, ct)
    print(message)

