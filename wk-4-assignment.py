with open("input.txt", "r") as file: data = file.read()

# Count all the text in input.txt
word_count = len(data.split())

# Convert all text to uppercase
upper_text = data.upper()

with open("output.txt", "w") as file:
    file.write(upper_text)
    file.write("\n\n")
    file.write(f"WORD COUNT: {word_count}")

print("Success! 'output.txt' has been created with the processed text and word count.")