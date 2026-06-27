
word = "HELLO"

ch_count={}             #  ==>EMPTY DICT

for ch in word:
    if ch in ch_count:
        ch_count[ch]+=1
    else:
       ch_count[ch]=1
    
print(ch_count)