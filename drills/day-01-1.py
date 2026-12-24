def count_words(text):
    clean = ""
    for ch in text.lower():
        if "a"<=ch<="z" or ch=="'":
            clean = clean+ch
        else:
            clean=clean+" "
    words=clean.split()
    counts={}
    for a in words:
        if a in counts:
            counts[a]=counts[a]+1
        else:
            counts[a]=1
    return counts
print(count_words("The door, the handle and THE lock."))
            