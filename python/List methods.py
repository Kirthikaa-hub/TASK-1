#LIST METHODS
#append
user_input = list(map(int, input().split()))
user_input.append(2)
print(user_input)
#clear
user_input = list(map(int, input().split()))
user_input.clear()
print(user_input)
#copy
user_input = list(map(int, input().split()))
b = user_input
print(b)
#count
user_input = list(map(int, input().split()))
a=user_input.count(1)
print(a)
#sort
user_input = list(map(int, input().split()))
user_input.sort()
print(user_input)
#insert
user_input = list(map(int, input().split()))
user_input.insert(3,5)
print(user_input)
#pop
user_input = list(map(int, input().split()))
user_input.pop()
print(user_input)
#reverse
user_input = list(map(int, input().split()))
user_input.reverse()
print(user_input)
#index
user_input = list(map(int, input().split()))
print(user_input.index(1))
#remove
user_input = list(map(int, input().split()))
user_input.remove(1)
print(user_input)

