#!/usr/bin/env python3

try:
    n = int(input("Nhập số nguyên dương N: "))
    if n <= 0:
        print("Vui lòng nhập số nguyên dương lớn hơn 0!")
    else:
        s = sum(i for i in range(1, n + 1) if i % 2 == 0)
        print(f"tổng các số chẵn từ 1 tới {n} là: {s}")
except ValueError:
    print("Dữ liệu nhập vào không hợp lệ!")
