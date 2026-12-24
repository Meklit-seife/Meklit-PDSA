#A log file is a file containing records of events or activities.
#context manager helps Python manage resources, such as open files.
#It opens the file for my code to use and ensures the file is closed when the with block finishes, even if an error occurs inside the block.
# with open("login.txt","r") as myfile:
with open("logs.txt", "r") as file:
        content = file.read()
print(content)
#except FileNotFoundError:
#print("The file was not found.")