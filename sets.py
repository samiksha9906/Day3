num={1,2,3,3,4,5}
print(num)
empty={}
print(empty)


emails=['a@g.com','s@g.com','j@g.com']
unique=list(set(emails))
print(unique)


s={1,2,3}
s.add(5)
s.remove(2)
s.discard(10)
s.pop()
s.clear()
print(s)


A={1,2,3} 
B={7,9,5}
C=A|B
print(C)
D=A&B
print(D)
E=A-B
print(E)
F=A^B
print(F)