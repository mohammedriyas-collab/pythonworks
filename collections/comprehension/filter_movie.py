

movies = {
    "kgf":10,
    "arm":9,
    "abcd":7,
    "bahubali":9,
    "vazha1":8,
    "vazha2":10
}

#display movies rating >8
#output/ ==> ["kgf","arm","bahubali""vazha1","vazha2"]


rating_filter = [k for k,v in movies.items() if  v > 8]
print(rating_filter)