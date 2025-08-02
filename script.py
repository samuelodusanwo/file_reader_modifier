"""
    File Read & Write Challenge 🖋️: Create a program that reads a file and writes a modified version to a new file.
    Error Handling Lab 🧪: Ask the user for a filename and handle errors if it doesn’t exist or can’t be read.
    Outcomes 🎉
"""

userFileInput = (input("Input the file name: "))

try:
    with open(userFileInput, 'r') as outputFile:
        data = outputFile.read()
        print("\nOriginal Content File:\n")
        print(data)
        
    yesNo = (input("\nDo you want to modify it? yes/no: ")).strip()
    
    if yesNo.lower() == "yes":
        userContent = input("update the file data: \n")
        
        inputNewFile = input("Enter the name of the new file to save changes: \n").strip()
        
        with open(inputNewFile, 'w') as file:
            file.write(userContent)
        print("File updated successfully!")
except FileNotFoundError:
    print(f"File name {userFileInput} does not exist. Please try again")