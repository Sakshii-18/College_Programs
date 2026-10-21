def get_max(*num):
    if len(num) ==0:
        return None
    max_num = num[0]
    for n in num:
        if n >max_num:
            max_num = n
    return max_num
print(get_max(3,12,32,42,2))   

def max_len(*num):
    max = num[0]
    for i in num:
        if len(i) > len(max):
            max = i
    return max
        
print(max_len('Sakshi','shreyaaa','Vaish','sarita'))
