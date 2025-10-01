import re
# collaborators Anita Hvistendal, Maria Flaten og Jørgen lundell larsen

sentences = [
    "Ali and Per and friends.",
    "Kari and Joe know each other.",
    "James has known Peter since school days."
]
print(f'{' ':>6}Friendships')
print(f'{' '*4}{'-'*15}')
for sentence in sentences:
    names = re.findall(r"\b[A-Z][a-z]*",sentence)
    print(f'{names[0]:>10} - {names[1]}')




