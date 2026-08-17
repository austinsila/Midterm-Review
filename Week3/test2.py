scores = [45, 80, 55, 30, 95]
results = []

for s in scores:
    if s >= 50:
        results.append("Pass")
    else:
        results.append("Fail")
        
print(results)