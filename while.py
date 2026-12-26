n=55
i=1
while i <=3:
    o = int(input(' guess:'))
    if o==n :
        print ("we got the number")
        break
    elif i==3:
        print("Out of Life")
    else:
        i=i+1
        print("ur wrong")
        
