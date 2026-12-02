languages = ["Python", "java", "C++", "javascript", "Go"]

ascending = sorted(languages)
print(ascending)
descending  = sorted(languages,reverse=True)
print(descending)
ascending2 = sorted(languages,key=str.lower)
print(ascending2)
descending2= sorted(languages,key=len,reverse=True)
print(descending2)
print(languages)