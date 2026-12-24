#Given 30 failed login attempts out of 120 total attempts, calculate and display the failure percentage using an f-string with two decimal places.
failed_attempts = 30
total_attempts = 120
failure_per=(failed_attempts/total_attempts)*100
print(f"failed percentage={failure_per:.2f}%")