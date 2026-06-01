#!/usr/bin/env python3

chuoi = input("Nhập vào một chuỗi: ")
cac_tu = chuoi.split()

so_tu = len(cac_tu)
print(f"Số từ trong chuỗi là: {so_tu}")

tu_dai = [word for word in cac_tu if len(word) > 5]
print("Các từ có độ dài lớn hơn 5 ký tự là:")
if tu_dai:
    for word in tu_dai:
        print(f"- {word}")
else:
    print("Không có từ nào dài hơn 5 kí tự!")
