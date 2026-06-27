"""
to find without duplicate letters and print"""
text = "pythonprogramingissimple"


ch_count={}

for ch in text:
     
    if ch in ch_count:
          ch_count[ch]+=1
    else:
          ch_count[ch]=1

for k,v in ch_count.items():   

    if v==1:
         print(k) 
