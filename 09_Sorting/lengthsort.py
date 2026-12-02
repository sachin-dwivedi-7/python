words = ["Developer", "AI", "Python", "Code", "Engineering"]

words.sort(key=len)
print(words)
words.sort(key=len,reverse=True)
print(words)

print(words[-1])
print(words[0])