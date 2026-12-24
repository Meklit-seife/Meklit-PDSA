#Given two lists containing usernames and login statuses, use zip() to print only usernames whose login status is "FAILED".
usernames = ["Meklit", "elleni", "John", "Dawed"]

statuses = ["SUCCESS", "FAILED", "SUCCESS", "FAILED"]

for username, status in zip(usernames, statuses):
    if status == "FAILED":
        print(username)