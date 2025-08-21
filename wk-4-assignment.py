fileName = input("Enter the input file name (with .txt extension): ")

try:
    with open(fileName, "r") as file: data = file.read()

    # Count all the text in input.txt
    word_count = len(data.split())

    # Convert all text to uppercase
    upper_text = data.upper()

    with open("output.txt", "w") as file:
        file.write(upper_text)
        file.write("\n\n")
        file.write(f"WORD COUNT: {word_count}")

        print("Success! 'output.txt' has been created with the processed text and word count.")

except FileNotFoundError:
    print(f"Error: The file '{fileName}' was not found.")
except Exception as e:
    print(f"An error occurred: {e}")