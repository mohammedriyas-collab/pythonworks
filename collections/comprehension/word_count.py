

words =["hai","hello","hai","hello"]

# {"hai : 2", "hello:2"}

word_count={w:words.count(w)   for w in words}
print(word_count)