# 1. Even or odd
a = int(input())
if a % 2==0:
    print("even")
else:
    print("odd")

# 2. Leap year (first attempt)
a = int(input())
if a % 4 == 0:
    if a % 100 != 0:
        print("leap")
else:
    print("nl")
if a % 400 == 0:
    print("leap")
else:
    print("nl")

# 3. Leap year (second attempt)
a = int(input())
if a % 4 == 0:
    if a % 100 != 0:
        if a % 400 == 0:
            print("leap")
        else:
            print("nl")
    else:
        print("leap")
else:
    print("nl")

# 4. Time conversion
a = int(input())
b = a // 3600
c = a % 3600
d = c // 60
e = d % 60
print(int(b), int(d), int(e))

# 5. Cost calculation
n = int(input())
m = int(input())
a = int(input())
b = int(input())
if a > b:
    x = (n // m) * b
    y = (n % m) * b
    z = x + y
    print(z)
else:
    x = (n // m) * b
    y = (n % m) * a
    z = x + y
    print(z)

# 6. While loop
i = 3
while i < 20 - i:
    i = i + 2
    print(i)

# 7. While loop
i = 3
while i < 20:
    i = i + 2
    print(i + 2)
    i = i + 1
print(i)

# 8. Sum of digits
num = int(input())
sum = 0
digit = 0
while num > 9:
    while num > 0:
        digit = num % 10
        num = num // 10
        sum = sum + digit
num = sum
print(num)

# 9. Count even digits
n = int(input())
eve = 0
m = 0
d = 0
i = 0
while n != 0:
    while n > 0:
        d = n % 10
        n = n // 10
        if d % 2 == 0:
            eve += 1
print(eve)

# 10. Sum of squares of digits
n = int(input())
m = 0
d = 0
i = 0
while n != 0:
    while n > 0:
        d = n % 10
        n = n // 10
        m = m + d ** 2
print(m)

# 11. Sum of digit powers
n = int(input())
m = 0
d = 0
i = 1
while n != 0:
    while n > 0:
        d = n % 10
        n = n // 10
        m = m + d ** i
        i += 1
print(m)

# 12. Weighted sum of digits
n = int(input())
t = n
x = 0
s = 0
c = 0
while n != 0:
    b = n % 10
    c = c + 1
    n = n // 10
n = t
for i in range(c, 0, -1):
    b = n % 10
    x = x + b * i
    n = n // 10
print(x)

# 13. Increasing star pattern
for j in range(5):
    for i in range(j + 1):
        print("*", end="")
    print()

# 14. Decreasing star pattern
n = 5
for j in range(5):
    for i in range(n - j):
        print("*", end="")
    print()

# 15. Star pattern
n = 5
for j in range(n):
    for i in range(n - j):
        print(" ", end="")
    for i in range(j + 1):
        print("*", end=" ")
    print()

# 16. Alphabet pattern
n = 5
for j in range(n):
    for i in range(n - j):
        print(" ", end="")
    for i in range(j + 1):
        print(chr(97 + i), end=" ")
    print()

# 17. Alphabet pattern
n = 5
for j in range(n):
    for i in range(n - j):
        print(" ", end="")
    for i in range(2 * j - 1):
        print(chr(97 + i), end="")
    print()

# 18. Alphabet palindrome pattern
n = 5
for i in range(n):
    for j in range(n - i):
        print("_", end="")
    x = 96
    for j in range(2 * i + 1):
        if j <= i:
            x = x + 1
            print(chr(x), end="")
        else:
            x = x - 1
            print(chr(x), end="")
    print()

# 19. Alphabet palindrome pattern with padding
n = 5
for i in range(n):
    for j in range(n - i):
        print("_", end="")
    x = 96
    for j in range(2 * i + 1):
        if j <= i:
            x = x + 1
            print(chr(x), end="")
        else:
            x = x - 1
            print(chr(x), end="")
    for j in range(n - i):
        print("_", end="")
    print()

# 20. Border pattern
n = 5
for i in range(n):
    for j in range(n):
        if i == 0 or i == n - 1 or j == 0 or j == n - 1:
            print("v", end=" ")
        else:
            print(" ", end=" ")
    print()

# 21. Border with alphabets
n = 5
c = 97
for i in range(n):
    for j in range(n):
        if i == 0 or i == n - 1 or j == 0 or j == n - 1:
            print("v", end=" ")
        else:
            print(chr(c), end=" ")
            c += 1
    print()

# 22. List methods
a = [3, 4, 5, 2, 7]
a.append(50)
print(a)
a.extend([5, 6, 7])
print(a)
a.insert(3, 300)
print(a)
a.pop()
print(a)
a.pop(2)
print(a)
a.remove(300)
print(a)
a.sort()
print(a)
a.sort(reverse=True)
print(a)
print(a.count(6))

# 23. Set methods
a = {2, 3, 4, 3, 3, 5, 6}
a.add(800)
print(a)
a.pop()
print(a)
a.remove(5)
print(a)
a.discard(6)
print(a)

# 24. Sum of odd elements
a = [4, 5, 5, 2, 3, 2, 12, 8, 7, 9]
count = 0
for i in a:
    if i % 2 != 0:
        count = count + i
print(count)

# 25. Sum of elements at even indices
a = [4, 5, 5, 2, 3, 2, 12, 8, 7, 9]
count = 0
for i in range(len(a)):
    if i % 2 == 0:
        count = count + a[i]
print(count)

# 26. Sum of elements at even indices using range
a = [4, 5, 5, 2, 3, 2, 12, 8, 7, 9]
s = 0
for i in range(0, len(a), 2):
    s = s + a[i]
print(s)

# 27. Add two lists
a = [1, 2, 3, 4, 5, 6]
b = [4, 5, 2, 7, 2, 6]
for i in range(len(a)):
    print(a[i] + b[i], end=" ")

# 28. Add lists in reverse order
a = [1, 2, 3, 4, 5, 6]
b = [4, 5, 2, 7, 2, 6]
for i in range(len(a)):
    print(a[i] + b[-1 - i], end=" ")

# 29. All pairs
a = [1, 2, 3, 4, 5, 6]
for i in range(len(a)):
    for j in range(i + 1, len(a)):
        print(a[i], a[j])

# 30. Frequency using count
a = [1, 2, 3, 4, 5, 5, 5, 6, 7, 8, 8, 8, 9, 9, 1]
c = 0
for i in range(len(a)):
    print(a[i], "-", a.count(a[i]))

# 31. Prime or not
n = 50
c = 0
for i in range(2, n):
    if n % i == 0:
        c = 1
        break
if c == 0:
    print("P")
else:
    print("NP")

# 32. Frequency using set
a = [6, 4, 5, 2, 5, 6, 7, 3, 1, 9, 5, 3, 5]
b = set(a)
c = 0
for i in b:
    c = 0
    for j in range(len(a)):
        if i == a[j]:
            c += 1
    print(i, "-", a.count(i))

# 33. Remove duplicates while preserving order
a = [5, 4, 3, 67, 2, 7, 3, 9, 1, 6, 8, 69]
s = set()
b = []
for j in a:
    if j not in s:
        b.append(j)
        s.add(j)
print(b)

# 34. Frequency using dictionary
a = [3, 9, 5, 6, 6, 6, 1, 7, 2, 4, 5, 8, 5, 9]
print(a)
b = {}
for v in a:
    if v not in b:
        b[v] = 1
    else:
        b[v] += 1
for v in b:
    print(v, "-", b[v])

# 35. Two sum
a = [20, 4, 2, 16, 6, 8, 5, 10, 13, 7, 18]
b = {}
y = 8
for i in range(len(a)):
    if y - a[i] not in b:
        b[a[i]] = i
    else:
        print(i, b[y - a[i]])
        break

# 36. Sliding window
a = [4, 6, 2, 3, 1, 7, 6, 8, 3, 2, 1, 1, 5, 3, 8, 2]
k = 14
mx = 0
l = 0
r = 0
s = 0
while r < len(a):
    s = s + a[r]
    while s > k:
        s = s - a[l]
        l += 1
    mx = max(mx, r - l + 1)
    r = r + 1
print(mx)
