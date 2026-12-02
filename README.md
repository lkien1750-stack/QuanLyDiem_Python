# QuanLyDiem_Python

Ung dung dong lenh bang Python doc du lieu diem mon Python va CSDL tu tep CSV, tinh diem trung binh, xep loai hoc luc, tim sinh vien co diem trung binh cao nhat va xuat bao cao tong hop.

## Yeu cau moi truong
- He dieu hanh: Linux / Ubuntu (may that, may ao hoac WSL2)
- Python 3.x
- Git

## Cau truc thu muc du an
- data/sinhvien.csv
- src/main.py
- tests/test_main.py
- result/baocao.txt
- .gitignore
- LICENSE
- README.md

## Huong dan chay chuong trinh va kiem thu
Chay kiem thu:
python3 -m unittest discover -s tests

Chay chuong trinh chinh:
python3 src/main.py

## Dinh dang du lieu dau vao va vi du ket qua
- Du lieu dau vao (data/sinhvien.csv): gom cac cot ma_sv,ho_ten,diem_python,diem_cSDL, diem tu 0 den 10. Vi du: SV01,Nguyen An,8.0,7.5.
- Vi du ket qua (result/baocao.txt): tong so sinh vien 5, diem trung binh cao nhat 8.75, sinh vien dat ket qua cao nhat Tran Binh (SV02).

## Thong tin tac gia
- Ho ten: Kien Luong Van
- Ma sinh vien: <Nhap ma sinh vien>
- Lop: <Nhap ten lop>
