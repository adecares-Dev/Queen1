# File Read and Write Utility

This Python utility reads the contents of a text file, modifies the content using a predefined function, and writes the result to a new file. The new file is named `modified_<original_filename>`. The sample modification function included in this script capitalizes every word in the original file.

## Features

- Reads a file specified by the user.
- Modifies the content using a customizable function.
- Saves the modified content to a new file with a `modified_` prefix.
- Handles errors gracefully (e.g., missing files, IO errors).

## How It Works

1. **User Input:**  
   The script prompts you to enter the name of the file you want to read and modify.

2. **Modification Function:**  
   By default, the script uses the `capitalize_words` function, which capitalizes the first letter of every word in the file. You can replace this function with any other function that takes a string as input and returns a modified string.

3. **Output:**  
   The modified content is saved to a new file named `modified_<original_filename>`.

## Example

Suppose you have a file named `sample.txt` containing:
```
hello world! this is a test file.
```

When you run the script and enter `sample.txt` as the filename, the output will be saved in `modified_sample.txt`:
```
Hello World! This Is A Test File.
```

## Usage

1. **Clone the repository:**
   ```bash
   git clone https://github.com/adecares-Dev/Queen1.git
   cd Queen1
   ```

2. **Ensure you have Python installed (version 3.x):**

3. **Run the script:**
   ```bash
   python <script_name>.py
   ```

4. **Follow the prompt to enter the filename you want to modify.**

## Customizing the Modification Function

You can define your own modification function and use it in place of `capitalize_words`. For example:

```python
def reverse_text(text):
    return text[::-1]

# Use reverse_text instead of capitalize_words
modification_function = reverse_text
```

## Error Handling

- **FileNotFoundError:**  
  If the specified file does not exist, an error message will be displayed.

- **IOError:**  
  If the file cannot be read or written, details will be printed.

- **Other Errors:**  
  Any unexpected errors will be reported.

## License

This project is licensed under the [MIT License](LICENSE).

---

