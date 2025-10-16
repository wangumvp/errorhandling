def count_words_in_file(filepath):
    """
    Reads a text file, counts the number of words, and returns the content and count.
    Handles file not found and other unexpected errors gracefully.
    """
    try:
        # Open the file safely in read mode
        with open(filepath, "r") as file:
            content = file.read()

        # Split content into words
        words = content.split()

        # Count the number of words
        word_count = len(words)

        return content, word_count

    except FileNotFoundError:
        # Specific error for missing files
        return None, f"❌ Error: The file '{filepath}' was not found. Please check the filename."
    except PermissionError:
        # Specific error for permission issues
        return None, f"❌ Error: You don't have permission to read the file '{filepath}'."
    except Exception as e:
        # General catch for any other unexpected error
        return None, f"❌ An unexpected error occurred: {e}"


if __name__ == "__main__":
    # Ask the user to enter the filename instead of hardcoding
    input_file = input("📄 Enter the name of the file to read (e.g., input.txt): ").strip()
    output_file = "output.txt"

    # Call the function
    content, result = count_words_in_file(input_file)

    if isinstance(result, int):
        # Convert the text to uppercase
        processed_text = content.upper()

        try:
            # Write the processed text and word count to output.txt
            with open(output_file, "w") as out:
                out.write("=== PROCESSED TEXT ===\n")
                out.write(processed_text + "\n\n")
                out.write(f"Word Count: {result}\n")

            print(f"✅ Success! '{output_file}' has been created with the processed text and word count.")
        except Exception as e:
            print(f"❌ Failed to write to '{output_file}': {e}")
    else:
        # Print the error message returned by the function
        print(result)
