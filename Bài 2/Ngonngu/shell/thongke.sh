#!/bin/bash

cd ../../Monan/Thucdon/

n=$(grep -c "Việt Nam" monan2.csv)
echo "Số dòng chứa chuỗi Việt Nam là: $n"
