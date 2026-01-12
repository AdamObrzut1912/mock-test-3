def f(d):
    total_num = 0
    counter = 0
    
    for i in d.values():
        total_num += i

    for i in d.values():
        if i > total_num/len(d):
            counter += 1
    return counter

   


print(f({"LO231":150, "BA787":120, "NZ15":30}))
print(f({"LO231":150, "BA787":20, "NZ15":30}))