magicians = ['alice', 'david', 'carolina'] 
for magician in magicians:
    print(f"Good afternoon {magician}.")

    
    To_do = []
for i in range(10):
    info = input("What I need to do ")
    To_do.append(info)
print(To_do)
for item in To_do:
    print(f"I want to {item}.")

for i in range(10):
    info = int(input("How much will you pay"))
    print(f"I will pay {info} to {To_do[i]}")