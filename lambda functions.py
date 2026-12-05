square=lambda X:X**2
add=lambda a,b:a+b
hi=lambda n="MCA":"Hello, "+n
is_even=lambda n:n%2==0
res=lambda m:"pass" if m>=40 else "fail"
print(square(6))
print(add(10,5))
print(hi())
print(is_even(7))
print(res(73))
print(res(30))
print((lambda x,y:x*y)(4,5))
