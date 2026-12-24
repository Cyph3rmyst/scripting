try:
    file = open("notes.txt", "r")
    contents = file.read()
    print(contents)

except FileNotFoundError as e:
    print(f"Error as {e}")

finally:
    file.close()
