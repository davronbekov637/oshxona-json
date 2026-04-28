import json

with open("products.JSON", "r") as file:
    mahsulotlar = json.load(file)

menyu = """
Menyuga xush kelibsiz!


1) Mevalar
2) Shrinliklar
3) Ichimliklar
4) Ovqatlar
0) chiqish
"""

print(menyu)

while True:
    print(menyu)
    tanlash = input("MEnyulardan birini kiritining: ")

    if tanlash == "Mevalar" or tanlash == "mevalar" or  tanlash == "1":
        for index, elem in enumerate(mahsulotlar["Mevalar"].items(), 1):
            print(f" {elem[0]} -> {elem[1]}-sum")
        break
    elif tanlash == "Shirnliklar" or tanlash == "shirinliklar" or tanlash == "2":
        for  elem in enumerate(mahsulotlar["Shrinliklar"].items(), 1):
            print(f"{elem[0]} -> {elem[1]}-sum")
        break
    elif tanlash == "Ichimliklar" or tanlash == "ichimliklar" or tanlash == "3":
        for index, elem in enumerate(mahsulotlar["Ichimliklar"].items(), 1):
            print(f"{elem[0]} -> {elem[1]}-sum")
        break
    elif tanlash == "Ovqatlar" or tanlash == "ovqatlar" or tanlash == "4":
        for index, elem in enumerate(mahsulotlar["Ovqatlar"].items(), 1):
            print(f"{elem[0]} -> {elem[1]}-sum")
        break

    elif tanlash == "0":
        print("Menyudan chiqildi")
        break
    else:
        print("Bu haftada dars yo'q yoki hafta nomi xato kiritildi!\n")
