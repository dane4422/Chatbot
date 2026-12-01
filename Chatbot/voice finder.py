import pyttsx4

engine = pyttsx4.init()
voices = engine.getProperty('voices')

while True:
    find = int(input("type number:"))
    if find < 3:
        print(f"{find}voice name is:",voices[find].name)
    elif find ==4:
        break
    else:
        print('none')