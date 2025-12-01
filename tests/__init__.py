"""
Configuration package initialization.
"""
a = ["ankitha verma","laxmi srini","sahil agrwal","bhuvam nayak","bhumi shiva"]
# o/p = ["AV","LS","BS"]
f = []
for i in a :
    if i[-1] in ('AEIOUaeiou'):
        var ,char = i.split()
        j =var[0].upper()+char[0].upper()
        f.append(j)
print(f)
# for i in a:
#     k = i.split(",")
#     p = k[0]
#     for j in a:
#         o = j.split(",")
#         s = o[0]




