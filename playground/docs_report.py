DOCS = ["doc1", "doc2", "doc3", "doc4"]
SCORES = [0.1, 0.2, 0.3, 0.4]

for num, (doc, score) in enumerate(zip(DOCS, SCORES, strict=True), start=1):
    print(f"{num:>2} {doc:<3} {score:<3}")
