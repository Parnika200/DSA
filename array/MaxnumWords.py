sentences = ["alice and bob love leetcode", "i think so too", "this is great thanks very much"]

max=0
for i in range(len(sentences)):
    words=sentences[i].split()
    if len(words)>max:
        max=len(words)
print(max)