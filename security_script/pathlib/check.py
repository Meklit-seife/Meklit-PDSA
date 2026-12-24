
#path is simply the location/address of our file or folder
#absolute path is the exact location of the file like 
#my house is at via antonio canova but the exact path /adress is via antonio canova 10
### path.lib is module and path is a class
###For example, it can help us:
#Check whether a file exists.
#Check whether something is a file.
#Check whether something is a directory.
#Find a file's parent folder.
#Combine folder paths and filenames.


# QUESTION: Use pathlib.Path to check whether logs.txt exists and whether it is a file or a directory
from pathlib import Path
folder = Path(__file__).resolve().parent #__file__display the path associated with your script.
path = folder / "logs.txt" #/ joins path components together
print("exists:",path.exists())
print("it is a file",path.is_file())
print("it is directory",path.is_dir())
print("Full path:", path.resolve()) #absolute location

