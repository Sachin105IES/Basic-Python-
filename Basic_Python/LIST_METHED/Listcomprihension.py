# 1 se 9 tak sabhi number ki list banao.
result = [i for i in range(10)]
print(result)

# o se 4 tak  ke numbero ke square ki  list banao.
result = [i*i for i in range(5)]
print(result)

# 0 se 9 tak ke sirf even numbers ki list banao.
result = [i for i in range(10) if i%2==0]
print(result)

# 0 se 9 tak ke sirf odd numbers ki list banao.
result = [i for i in range(10) if i%2!=0]
print(result)

# 0 se 5 tak ke number ke liye agar number even hai to even likho or odd hai to odd likho
result = ["Evrn" if i%2==0 else "Odd" for i in range(5)]
print(result)

# 0 se 4 tak ke  har number ko 2 se multiply karke list banao.
result = [i*2 for i in range(5)]
print(result)

# 0 se 14 tak ke ese numbers ki list banao jo 3 se divisible ho .
result = [i for i in range(15) if i%3==0]
print(result)

# marks ki list di hai [10,40,50,20] 33 ya usse jada marks par "Pass" usse kam par "fail".
marks =  [10,40,50,20]
result = [ "Pass" if i >=33 else "Fail" for i in marks]
print(result)

# 0 se 4 tak ke  har number ko 5 se add karke list banao.
result = [i+5 for i in range(5)]
print(result)


