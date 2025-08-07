# # import os

# # FILENAME = "data.txt"

# # # CREATE / WRITE
# # def create_file():
# #     with open(FILENAME, "w") as f:
# #         f.write("Line 1: Hello\n")
# #         f.write("Line 2: World\n")
# #     print("File created and written.")

# # # READ
# # def read_file():
# #     if os.path.exists(FILENAME):
# #         with open(FILENAME, "r") as f:
# #             print("Reading File:")
# #             print(f.read())
# #     else:
# #         print("File does not exist.")

# # # UPDATE
# # def update_file():
# #     if os.path.exists(FILENAME):
# #         with open(FILENAME, "r") as f:
# #             lines = f.readlines()

# #         # Modify specific line (e.g., 2nd line)
# #         if len(lines) >= 2:
# #             lines[1] = "Line 2: Updated World\n"

# #         with open(FILENAME, "w") as f:
# #             f.writelines(lines)
# #         print("File updated.")
# #     else:
# #         print("File does not exist.")

# # # DELETE
# # def delete_file():
# #     if os.path.exists(FILENAME):
# #         os.remove(FILENAME)
# #         print("File deleted.")
# #     else:
# #         print("File does not exist.")

# # # MENU
# # def menu():
# #     while True:
# #         print("\n--- FILE CRUD MENU ---")
# #         print("1. Create/Write File")
# #         print("2. Read File")
# #         print("3. Update File")
# #         print("4. Delete File")
# #         print("5. Exit")
# #         choice = input("Enter your choice: ")

# #         if choice == '1':
# #             create_file()
# #         elif choice == '2':
# #             read_file()
# #         elif choice == '3':
# #             update_file()
# #         elif choice == '4':
# #             delete_file()
# #         elif choice == '5':
# #             break
# #         else:
# #             print("Invalid choice!")

# # # Run
# # menu()

# # Create or Write (C)
# with open("data.txt", "w") as f:
#     f.write("Hello\n")
#     f.write("World\n")

# # Read (R)
# with open("data.txt", "r") as f:
#     print("Reading file:")
#     print(f.read())

# # Update (U) - Appending a new line
# with open("data.txt", "a") as f:
#     f.write("This is an added line.\n")

# # Read again to confirm update
# with open("data.txt", "r") as f:
#     print("After update:")
#     print(f.read())

# # Delete (D)
# import os
# if os.path.exists("data.txt"):
#     os.remove("data.txt")
#     print("File deleted.")
# else:
#     print("File not found.")

thislist = ["apple", "banana", "cherry"]
print(len(thislist))

list1 = ["apple", "banana", "cherry"]
list2 = [1, 5, 7, 9, 3]
list3 = [True, False, False]

print(list1)
print(list2)
print(list3)