age = int(input("กรอกอายุ: "))

if age < 12:
    price = 80
elif age <= 59:
    price = 150
else:
    price = 100

print("ราคาตั๋ว =", price, "บาท")