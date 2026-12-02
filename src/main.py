import csv
from pathlib import Path
from typing import Dict, List, Optional


def tinh_diem_trung_binh(diem_python: float, diem_csdl: float) -> float:
    """Tính điểm trung bình của hai môn Python và CSDL."""
    for diem in (diem_python, diem_csdl):
        if isinstance(diem, bool) or not isinstance(diem, (int, float)):
            raise ValueError("Điểm phải là giá trị số.")
        if diem < 0 or diem > 10:
            raise ValueError("Điểm phải nằm trong khoảng từ 0 đến 10.")
    return round((float(diem_python) + float(diem_csdl)) / 2, 2)


def xep_loai(diem_tb: float) -> str:
    """Xếp loại học lực dựa trên điểm trung bình."""
    if isinstance(diem_tb, bool) or not isinstance(diem_tb, (int, float)):
        raise ValueError("Điểm trung bình phải là giá trị số.")
    if diem_tb < 0 or diem_tb > 10:
        raise ValueError("Điểm trung bình phải nằm trong khoảng từ 0 đến 10.")

    if diem_tb >= 8.0:
        return "Giỏi"
    if diem_tb >= 6.5:
        return "Khá"
    if diem_tb >= 5.0:
        return "Trung bình"
    return "Yếu"


def doc_du_lieu(duong_dan_csv: str) -> List[Dict]:
    """Đọc dữ liệu sinh viên từ tệp CSV và tính điểm trung bình, xếp loại."""
    path = Path(duong_dan_csv)
    if not path.is_file():
        raise FileNotFoundError(f"Không tìm thấy tệp dữ liệu: {duong_dan_csv}")

    danh_sach_sv: List[Dict] = []
    with path.open(mode="r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            raise ValueError("Tệp CSV rỗng hoặc thiếu dòng tiêu đề.")

        field_map = {name.strip().lower(): name for name in reader.fieldnames if name}
        required_keys = ["ma_sv", "ho_ten", "diem_python", "diem_csdl"]
        for key in required_keys:
            if key not in field_map:
                raise ValueError(f"Thiếu cột bắt buộc trong CSV: {key}")

        for idx, row in enumerate(reader, start=2):
            ma_sv = (row[field_map["ma_sv"]] or "").strip()
            ho_ten = (row[field_map["ho_ten"]] or "").strip()
            raw_py = (row[field_map["diem_python"]] or "").strip()
            raw_db = (row[field_map["diem_csdl"]] or "").strip()

            if not ma_sv or not ho_ten:
                raise ValueError(f"Dòng {idx}: Thiếu mã sinh viên hoặc họ tên.")

            try:
                diem_py = float(raw_py)
                diem_db = float(raw_db)
            except ValueError as exc:
                raise ValueError(
                    f"Dòng {idx} ({ma_sv}): Điểm không hợp lệ ('{raw_py}', '{raw_db}')."
                ) from exc

            try:
                diem_tb = tinh_diem_trung_binh(diem_py, diem_db)
            except ValueError as exc:
                raise ValueError(f"Dòng {idx} ({ma_sv}): {exc}") from exc

            danh_sach_sv.append(
                {
                    "ma_sv": ma_sv,
                    "ho_ten": ho_ten,
                    "diem_python": diem_py,
                    "diem_csdl": diem_db,
                    "diem_tb": diem_tb,
                    "xep_loai": xep_loai(diem_tb),
                }
            )

    return danh_sach_sv


def tim_sv_diem_cao_nhat(danh_sach_sv: List[Dict]) -> Optional[Dict]:
    """Tìm sinh viên có điểm trung bình cao nhất."""
    if not danh_sach_sv:
        return None
    return max(danh_sach_sv, key=lambda sv: sv["diem_tb"])


def tao_noi_dung_bao_cao(danh_sach_sv: List[Dict]) -> str:
    """Tạo nội dung bảng điểm và báo cáo tổng hợp."""
    lines = [
        "BÁO CÁO KẾT QUẢ HỌC TẬP SINH VIÊN",
        "-" * 72,
        f"{'Mã SV':<10} {'Họ tên':<20} {'Python':<8} {'CSDL':<8} {'ĐTB':<8} {'Xếp loại':<12}",
        "-" * 72,
    ]
    for sv in danh_sach_sv:
        lines.append(
            f"{sv['ma_sv']:<10} {sv['ho_ten']:<20} "
            f"{sv['diem_python']:<8.2f} {sv['diem_csdl']:<8.2f} "
            f"{sv['diem_tb']:<8.2f} {sv['xep_loai']:<12}"
        )

    lines.append("-" * 72)
    tong_sv = len(danh_sach_sv)
    top_sv = tim_sv_diem_cao_nhat(danh_sach_sv)
    lines.append(f"Tổng số sinh viên: {tong_sv}")
    if top_sv:
        lines.append(f"Điểm trung bình cao nhất: {top_sv['diem_tb']:.2f}")
        lines.append(
            f"Sinh viên đạt kết quả cao nhất: {top_sv['ho_ten']} ({top_sv['ma_sv']}) - ĐTB: {top_sv['diem_tb']:.2f}"
        )
    else:
        lines.append("Điểm trung bình cao nhất: N/A")
        lines.append("Sinh viên đạt kết quả cao nhất: Không có dữ liệu")

    return "\n".join(lines)


def luu_bao_cao(noi_dung: str, duong_dan_bao_cao: str) -> None:
    """Lưu báo cáo ra tệp văn bản."""
    path = Path(duong_dan_bao_cao)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(noi_dung + "\n", encoding="utf-8")


def main() -> None:
    duong_dan_csv = "data/sinhvien.csv"
    duong_dan_bao_cao = "result/baocao.txt"
    try:
        danh_sach_sv = doc_du_lieu(duong_dan_csv)
    except (FileNotFoundError, ValueError) as err:
        print(f"Lỗi: {err}")
        return

    bao_cao = tao_noi_dung_bao_cao(danh_sach_sv)
    print(bao_cao)
    luu_bao_cao(bao_cao, duong_dan_bao_cao)
    print(f"\nĐã lưu báo cáo tại: {duong_dan_bao_cao}")


if __name__ == "__main__":
    main()
