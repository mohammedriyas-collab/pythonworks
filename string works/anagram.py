"""
anagram  = eg  => word1= "pen"
                  word2= "nep"

                  the anagram say's  word1 and word2 are equal in number of letters and character,
                  they maybe change with their possition of charachter/letters
"""

word1 = "stneli"

word2 ="listen"
anagram=True

for ch in word1:
    if word1.count(ch) != word2.count(ch):

        anagram= False
    
    break
print(anagram)

