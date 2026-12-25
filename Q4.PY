# s = "BCDEF"

# l = list(s)

# for i in range(0, len(l)-1, 2):
#     l[i], l[i+1] = l[i+1], l[i]

# result = "".join(l)

# print("Output:", result)
s = "ABCDEF"

l = list(s)

for i in range(0, len(l)-1, 2):
    temp = l[i]
    l[i] = l[i+1]
    l[i+1] = temp

print("Output:", "".join(l))