import re

PATTERN = re.compile(
    r"""^\s*
        ([A-Z][a-zA-Z]+)      # første navn
        [^A-Z\n]*             # ingen andre kapitalord
        ([A-Z][a-zA-Z]+)      # andre navn
        [^A-Z\n]*             # resten
        [.!?]?\s*$
    """,
    re.VERBOSE
)

def extract_friendships(sentences):
    pairs = []
    print(f'{6*' '}Friendships: \n {15*'-':>18}')
    for s in sentences:
        m = PATTERN.match(s)
        if m:
            pairs.append((m.group(1), m.group(2)))
            print(f'{m.group(1):>10} - {m.group(2)}')
    return pairs

# test
sentences = [
    "Ali and Per and friends.",
    "Kari and Joe know each other.",
    "James has known Peter since school days."
]


answers = extract_friendships(sentences)  



