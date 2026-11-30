secret_count = 0

with open("sample.env", "r") as file:
    for line_num, line in enumerate(file, start=1):
