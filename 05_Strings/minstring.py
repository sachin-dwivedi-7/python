words = ["Python", "Java", "Developer", "Backend", "AI"]

print(min(words))
shortest = min(words,key=len)
print(shortest)
print(len(shortest))
print(words.index(shortest))