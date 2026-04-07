#Float
#height = 250.5
#print("Your height is: " + str(height) + "cm")

#human = not True
#print (type(human))

#input testing and string concatenation with f{}
#name = input("What is your name?: ")
#age = int(input("How are old are you?: "))

#print(f"Hello {name} of {age/2} years\n")

#testing backslash method on double quote
#print("Welcome \"bro\" ")

#print("""kimberly's names are: 
      #\t-Glory
      #\t-Osas""")

#text = """
#python is easy to learn.
#python is powerful.
#many people love python."""
#print(text.count(""))
      

# Transformation and split

#price = "+49 (176) 123-4567"

#print(price.split(" ")*2)

#print(price.replace(" ", "").replace
#      ("+", "00").replace
#      ("(", "").replace
#      ("-", "").replace(")", "")) 


#testing indexing and text extraction, including slicing
#using [start:end:step]

#index => extracting only one char from a string 
#greetings = "Welcome!"

#extract first char
#print(greetings[0])

#extract last char
#print(greetings[7])

#extract first & third char
#print(greetings[0:3])

#slicing => Extracting multiple char or part of a sub-string
#number = "+49 (176) 123-4567"

#extracting (176)
#print(number[4:9])

# whitespace Cleanup
#using .lstrip() to remove space on the left side of a string
#using .rstrip() to remove space on the right side of a string
#using .strip() to remove space on the both sides of a string

#Bestpractice - trim spaces from userinput and remove unwanted characters, 
# use .strip() to remove spaces from userinput
#not in the middle of a string e.g "Social media"

#challenge
person = "968-Maria, ( D@t@ Engineer ) ;; 27y  "

#solution
print(person.replace("968-Maria,", "name: maria |")
      .replace("( D@t@ Engineer )", "role: data engineer |")
      .replace(";;", "age:").replace("27y  ","27"))
