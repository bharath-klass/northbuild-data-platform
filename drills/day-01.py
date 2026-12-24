def count_words(text):
    counts = {}
    word = ""
    for ch in text.lower()+" ":
        if "a"<=ch<="z" or ch=="'":
            word = word+ch
        elif word!="":
            if word in counts:
                counts[word]=counts[word]+1
            else:
                counts[word]=1
            word=""
    return counts
print(count_words("The door, the handle and THE lock."))
    