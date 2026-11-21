string = "bobstermasterrr"
s = {k: string.count(k) for k in set(string)}
print(s)

def yielda(*_, string1):
    for s in string1:
        yield s

po_bukvam = yielda(string1 = string)

for i in po_bukvam:
    print(i, end=", ")