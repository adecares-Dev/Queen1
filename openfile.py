def file_read_and_write(file_name, modification_function):
    try:
        
        with open(file_name, 'r') as file:
            file_contents = file.read()
        modified_contents = modification_function(file_contents)
       
        with open(f"modified_{file_name}", 'w') as modified_file:
            modified_file.write(modified_contents)
   
    except FileNotFoundError:
        print(f"Error: The file '{file_name}' does not exist.")
   
    except IOError as io_error:
        print(f"Error: {io_error}. The file '{file_name}' cannot be read.")
    
    except Exception as e:
        print(f"Unexpected error: {e}.")

def capitalize_words(text):
    return ' '.join(word.capitalize() for word in text.split())

# Ask user for a filename
filename = input("Enter the name of the file to read and modify: ")

# Ask user for a modification function
# Since the user cannot input Python code directly, let's assume we have predefined functions
modification_function = capitalize_words  # Example of a modification function

# Call the file_read_and_write function
file_read_and_write(filename, modification_function)


