import matplotlib.pyplot as plt

a = [] 
b = [] 

with open('data.csv', 'r') as file:
    next(file)
    for line in file:
        parts = line.strip().split(',')

        a.append(parts[0])      
        b.append(int(parts[1])) 

plt.bar(a, b)
plt.show()

plt.pie(b, labels=a)
plt.show()