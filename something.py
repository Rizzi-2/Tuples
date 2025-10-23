def palind(r):
    e = len(r) -1
    s = 0
    while(s<e):
        if(r[s]!= r[e]):
            return False
        s+=1
        e-=1
    return True

def palindrome(inputs):
    return True if inputs == inputs[::-1] else False

r = (1,2,3,3,2,1)
if palind(r):
    print("It is a FLIP FLOP")
else:
    print("It is not a FLIP FLOP")

if palindrome(r):
    print("It is a FLIP FLOP")
else:
    print("It is not a FLIP FLOP")
    
