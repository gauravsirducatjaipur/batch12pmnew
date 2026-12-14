# # # # print("------------------------------------------------------------------------")
# # # # print("\t\t\t\tYOUR RESTURANT\t\t\t")
# # # # print("                           GOOD FOOD . GREAT MEMORIES                        ")
# # # # print("------------------------------------------------------------------------")
# # # # print("BILL NO.\t\t:\t\t\t\tSTQ1335/GGJS676")

# # # # DATE = input("DATE\t\t\t:\t\t\t\t")

# # # # print("\rDATE\t\t\t:\t\t\t\t" + DATE + " / December / 2026")

# # # # print("Time\t\t\t:\t\t\t\t12:30 P.M.")
# # # # print("Order Type\t\t:\t\t\t\tDin In")
# # # # print("Table No.\t\t:\t\t\t\tT-007")
# # # # print("Token No.\t\t:\t\t\t\tA45")
# # # # print("-------------------------------------------------------------------------")



# # # print("------------------------------------------------------------------------")
# # # print("\t\t\t\tYOUR RESTURANT\t\t\t")
# # # print("                           GOOD FOOD . GREAT MEMORIES                        ")
# # # print("------------------------------------------------------------------------")
# # # print("BILL NO.\t\t:\t\t\t\tSTQ1335/GGJS676")

# # # DATE = input("DATE\t\t\t:\t\t\t\t")

# # # print("\b" * 30, end="")
# # # print(DATE + " / December / 2026")

# # # print("Time\t\t\t:\t\t\t\t12:30 P.M.")
# # # print("Order Type\t\t:\t\t\t\tDin In")
# # # print("Table No.\t\t:\t\t\t\tT-007")
# # # print("Token No.\t\t:\t\t\t\tA45")
# # # print("-------------------------------------------------------------------------")


# # print("------------------------------------------------------------------------")
# # print("\t\t\t\tYOUR RESTURANT\t\t\t")
# # print("                           GOOD FOOD . GREAT MEMORIES                        ")
# # print("------------------------------------------------------------------------")

# # print("BILL NO.\t\t:\t\t\t\tSTQ1335/GGJS676")

# # print("DATE\t\t\t:\t\t\t\t", end="")
# # DATE = input()

# # # Erase only the entered date
# # print("\r\b" * len(DATE) + " " * len(DATE) + "\b" * len(DATE), end="")

# # # Print complete date on the same line
# # print(DATE + " / December / 2026")

# # print("Time\t\t\t:\t\t\t\t12:30 P.M.")
# # print("Order Type\t\t:\t\t\t\tDin In")
# # print("Table No.\t\t:\t\t\t\tT-007")
# # print("Token No.\t\t:\t\t\t\tA45")

# # print("-------------------------------------------------------------------------")




# DATE = input("DATE\t\t\t:\t\t\t\t")
# print("\r")
# print(DATE + " / December / 2026")



# print("DATE\t\t\t:\t\t\t\t", end="")
# DATE = input()

# # Move cursor to the previous line
# print("\033[A", end="")

# # Move cursor to the end of the previous line
# print("\033[999C", end="")

# # Erase entered date
# print("\b" * len(DATE), end="")
# print(" " * len(DATE), end="")
# print("\b" * len(DATE), end="")

# # Print complete date
# print(DATE + " / December / 2026")


# print("DATE\t\t\t:\t\t\t\t", end="")
# DATE = input()

# # Move cursor to previous line
# print("\033[A", end="")

# # Move cursor to the end of previous line
# print("\033[999C", end="")

# # Erase 12
# print("\b\b  \b\b", end="")

# # Print complete date
# print(DATE + " / December / 2026")












# print("DATE\t\t\t:\t\t\t\t", end="")

# # Save cursor position
# print("\033[s", end="")

# DATE = input()

# # Restore cursor position
# print("\033[u", end="")

# # Print date on the same line
# print(DATE + " / December / 2026")  



DATE = input("DATE\t\t\t:\t\t\t\t")

print("\033[A\r", end="")
print(f"DATE\t\t\t:\t\t\t\t{DATE} / December / 2026")