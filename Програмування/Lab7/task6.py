import os, math
labpath = os.path.normpath(r"C:\\lab7\\Averchenko")
textpath = os.path.join(labpath, "1.txt")

print("Розмір початкового файлу (початкове кодування): ", os.path.getsize(textpath), "байт")

with open(textpath, "r", encoding="Windows-1251") as mainfile:
    text = mainfile.read()
    textbytes = bytes(text, "utf-8")
    textbytessize = len(textbytes)
    print("Розмір початкового файлу (UTF-8): ", textbytessize, "байт")
    partsize = math.ceil(textbytessize / 3)

    for i in range(3):
        textpartpath = os.path.join(labpath, f"1part{i + 1}.txt")
        with open(textpartpath, "wb") as textpart:
            textpart.write(textbytes[(partsize * i):(partsize * (i + 1))])
        print(f"Розмір частини {i + 1}: ", os.path.getsize(textpartpath), "байт")

    firstsentenceindex = int(input("Введіть номер початкового речення: "))
    requiredsentenceindex = int(input("Ввведіть необхідну кількість речень: "))
    if firstsentenceindex > 0 and requiredsentenceindex > 0:
        requiredsentenceindex += firstsentenceindex
        cursentenceindex = 1
        firstindex = 0
        textforsearch = text.replace("\n", " ")
        while (cursentenceindex < firstsentenceindex):
            threedotsindex = textforsearch.find("... ", firstindex)
    
            firstindex = min(
                threedotsindex,
                textforsearch.find(". ", firstindex),
                textforsearch.find("! ", firstindex),
                textforsearch.find("? ", firstindex),
            )

            if (firstindex == -1):
                print("Речення з заданим номером в тексті не існує")
                break
    
            firstindex += 4 if threedotsindex == firstindex else 2
            cursentenceindex += 1

        if (firstindex != -1):
            lastindex = firstindex + 1
            while (cursentenceindex < requiredsentenceindex):
                threedotsindex = textforsearch.find("... ", lastindex)
    
                lastindex = min(
                    threedotsindex,
                    textforsearch.find(". ", lastindex),
                    textforsearch.find("! ", lastindex),
                    textforsearch.find("? ", lastindex),
                )
    
                if (lastindex == -1):
                    print("Запит на завелику кількість речень")
                    break
    
                lastindex += 4 if threedotsindex == lastindex else 2
                cursentenceindex += 1
    
        if (firstindex != -1 and lastindex != -1):
            with open(os.path.join(labpath, "textstrip.txt"), "w") as textstrip:
                textstrip.write(text[firstindex:lastindex].strip())
    else:
        print("Номер початкового речення та кількість речень повинні бути коректними")