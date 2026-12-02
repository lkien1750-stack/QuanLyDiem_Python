# QuanLyDiem_Python

Ứng dụng dòng lệnh bằng Python đọc dữ liệu điểm học tập (môn Python và CSDL) từ tệp CSV, tính điểm trung bình, xếp loại học lực, tìm sinh viên có điểm trung bình cao nhất và xuất báo cáo tổng hợp.

## Yêu cầu môi trường

- Hệ điều hành: Linux / Ubuntu (máy thật, máy ảo hoặc WSL2)
- Python 3.x
- Git

## Cấu trúc thư mục dự án

```text
QuanLyDiem_Python/
├── data/
│   └── sinhvien.csv
├── src/
│   └── main.py
├── tests/
│   └── test_main.py
├── result/
│   └── baocao.txt
├── .gitignore
├── LICENSE
└── README.md

## Hướng dẫn chạy chương trình và kiểm thử

Chạy kiểm thử đơn vị:

```bash
python3 -m unittest discover -s tests

## Thông tin tác giả

- Họ tên: Kien Luong Van
- Mã sinh viên: 2400151
- Lớp: CNTT 4818
- Học phần: Linux và Lập trình mã nguồn mở
- GitHub: lkien1750-stack
