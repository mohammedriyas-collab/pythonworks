"""
9. Write a program to check character type:
   Alphabet → check uppercase or lowercase
   Digit → print "Number"
   Special character → print "Special Character"

   
"""

char = input("enter the character:")

if char.isalpha():
    
    print("alphabet")

elif char.isdigit():
    
    print("number")

elif not char.isalnum():
    
    print("special character") 