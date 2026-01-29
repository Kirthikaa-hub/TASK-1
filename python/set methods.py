#set methods
#add
a = set(map(int,input().split()))
a.add(4)
print(a)
#clear
a = set(map(int,input().split()))
a.clear()
print(a)
#discard
a = set(map(int,input().split()))
a.discard(10)
print(a)
#pop
a = set(map(int,input().split()))
print(a.pop())
#remove
a = set(map(int,input().split()))
a.remove(1)
print(a)