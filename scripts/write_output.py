from pathlib import Path

message_path = Path("results/Day1_message.txt")
message = "I wrote this file using Python! \n My name is Nathaniel"
message = message + "\n I am learning Python at NGP Coding Bootcamp"

message_path.write_text(message)



print("Done")
