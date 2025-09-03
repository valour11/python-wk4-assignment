
# Question 1: Create a program that reads a file and writes a modified version to a new file.

with open("aboutMe.txt", "r") as file:
    file.read() # reads the entire content of the file

with open("aboutMeClone.txt", "w") as file:
    content = file.write("I am an aspiring developer in plp!\n")

with open("aboutMe.txt", "a") as file:
    file.write("learning with PLP")
