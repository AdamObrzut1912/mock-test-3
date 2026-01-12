def f(fnc,res):
    
    new_arr = list(filter(fnc, res))
    min_val = min(new_arr)
    max_val = max(new_arr)

    return max_val - min_val

res = [95,90,20,50,70]
fnc1 = lambda x: x > 50
print(f(fnc1,res))
fnc2 = lambda x: x>30 and x<90
print(f(fnc2,res))