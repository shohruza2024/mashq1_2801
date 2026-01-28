# 1. 
s = "racecar"
print(s == s[::-1])


# 2. 
s = "python is very powerful"
result = ""
for word in s.split():
    result += word.capitalize() + " "
print(result.strip())


# 3. 
s = "programming"
freq = {}
for ch in s:
    freq[ch] = freq.get(ch, 0) + 1

max_char = ""
max_count = 0
for k, v in freq.items():
    if v > max_count:
        max_count = v
        max_char = k
print(max_char)


# 4.
s = "a1b2c3d4"
digits = ""
for ch in s:
    if ch.isdigit():
        digits += ch
print(digits)


# 5.
s = "hello world python"
result = ""
for word in s.split():
    result += word[::-1] + " "
print(result.strip())
