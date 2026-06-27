 
char =input("enter the letter:").lower()



match char:
    case 'a'|'e'|'i'|'o'|'u':  print("vowel")

    case _:print("consonant")

