#any() is a built-in Python function that returns True if at least one element in an iterable is truthy.
statuses = [
    "SUCCESS",
    "SUCCESS",
    "FAILED",
    "SUCCESS"
]
failed_logins=any(status == "FAILED" for status in statuses)
print(failed_logins)
#using if
if any(status=="FAILED" for status in statuses):
    print("at least one failed login detected")
else:
    print("NO failed attempt")