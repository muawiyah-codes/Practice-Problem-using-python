# Count lines and words

with open("sample.txt", "r") as file:
    lines = file.readlines()

num_lines = len(lines)
num_words = sum(len(line.split()) for line in lines)

print("Number of lines:", num_lines)
print("Number of words:", num_words)