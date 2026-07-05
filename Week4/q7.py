def process_file_with_lambda(file_name):
    with open(file_name, "r") as file:
        lines = file.readlines()

    processed_lines = list(map(lambda line: line.upper(), lines))

    with open(file_name, "w") as file:
        file.writelines(processed_lines)

process_file_with_lambda("a.txt")