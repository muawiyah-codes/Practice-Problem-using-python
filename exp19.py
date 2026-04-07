# Log file writer

import datetime

message = input("Enter log message: ")

with open("log.txt", "a") as file:
    file.write(f"{datetime.datetime.now()} - {message}\n")

print("Log written successfully.")