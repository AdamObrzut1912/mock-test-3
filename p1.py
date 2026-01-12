def f(word):
    wyraz = ""
    for j in range(len(word)):
        if j == 0:
            wyraz += word[j].upper()+word[j+1:]+"-"
        elif j == len(word)-1:
            wyraz += word[0:j]+word[j].upper()+word[j+1:]
        else:
            wyraz += word[0:j]+word[j].upper()+word[j:]+"-"
        
    return wyraz

print(f("water"))
    