
magazin = "panamacanel"

note = "man"

#ransom note 
#not a ransom note 

for ch in note:
    if ch not in magazin:
        print("not a ransome note")

        break
else:
        print("ransiom note:")
     


print("==OR===")


magazin_set = set(magazin)

note_set = set(note)

print(note_set.issubset(magazin_set))

     
