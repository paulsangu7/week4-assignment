def modify_text(text):
    """
    Simple function to modify the text.
    """
    return text.upper()


try:
    # Ask user for input file
    input_file = input("Enter the filename to read: ")

    # Try to open and read file
    with open(input_file, "r") as f:
        content = f.read()

    # Modify content
    modified_content = modify_text(content)

    # Write to new file
    output_file = "modified_" + input_file
    with open(output_file, "w") as f:
        f.write(modified_content)

    print(f"Success! Modified content written to {output_file}")

except FileNotFoundError:
    print("Error: The file does not exist.")
except PermissionError:
    print("Error: You don’t have permission to read this file.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
