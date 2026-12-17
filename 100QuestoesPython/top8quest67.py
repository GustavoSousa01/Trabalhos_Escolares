python = ["Gustavo", "Romário", "Samuel", "Ferreira", "Isadora", "Wesley"]
robot = ["Romário", "Diogo", "Gabriel", "Kelton", "Isadora", "Samuel"]
pybot = []
sopy = []
sobot = []


for i in python:
    if i in robot:
        pybot.append(i)

for i in python:
    if not i in pybot:
        sopy.append(i)

for i in robot:
    if not i in pybot:
        sobot.append(i)

python = sorted(python)
robot = sorted(robot)
pybot = sorted(pybot)
sopy = sorted(sopy)
sobot = sorted(sobot)

print("Alunos cadastrados em python:\n")
for i in python:
    print(i)

print("\nAlunos cadastrados em robotica:\n")
for i in robot:
    print(i)

print("\nALunos cadastrados em python e robotica:\n")
for i in pybot:
    print(i)

print("\nAlunos cadastrados apenas em python:\n")
for i in sopy:
    print(i)


print("\nAlunos cadastradosm apenas em robotica:\n")
for i in sobot:
    print(i)

print(f"\nTotal cadastrados: {len(python) + len(robot)}")
print(f"Total curso individual: {len(sopy) + len(sobot)}")