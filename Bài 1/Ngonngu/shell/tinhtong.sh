#!/bin/bash

cd ../../Sanpham/Doanh\ thu/
sum=$(awk -F',' '{sum += $2} END {print sum}' doanhso.csv)

echo "Tổng doanh thu là: $sum"
