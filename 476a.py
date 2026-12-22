n,m=map(int,(input().split())) 
if m>n: 
    print (-1)
else: 
    min=n//2
    if n%2!=0: 
        min+=1 
    while min%m!=0: 
        min+=1 
    if min>n: 
        print (-1)
    else: 
        print (min) 