

note = "pain"

magazine = "Pneumonoultramicroscopicsilicovolcanoconiosis"

container_word = True

for ch in note:

    if magazine.find(ch)==-1:

        container_word= False

        break

print(container_word)



