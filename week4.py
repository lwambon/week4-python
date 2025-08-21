def modify_file_content(content):
    
    return content.upper()

def modify_file_content(content):
    
    return content.upper()

try:
   
    input_filename = input("My File ")

    
    with open(input_filename, "r") as infile:
        original_content = infile.read()

    
    modified_content = modify_file_content(original_content)

    
    output_filename = "modified_" + input_filename

    
    with open(output_filename, "w") as outfile:
        outfile.write(modified_content)

    print(f" File processed successfully! Modified content saved to '{output_filename}'.")

except FileNotFoundError:
    print(" Error: The file does not exist. Please check the filename and try again.")
except IOError:
    print(" Error: Unable to read or write to the file. Check permissions or file status.")
except Exception as e:
    print(f" Unexpected error: {e}")
