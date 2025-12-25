# 🚀 Quick Start Guide

Hướng dẫn nhanh để chạy ứng dụng Hệ thống Phê duyệt Khoản vay.

## ⚡ Chạy ngay trong 3 bước

### Bước 1: Clone Repository
```bash
git clone <repository-url>
cd "LOAN APPROVAL CLASSISFICATION DATASET"
```

### Bước 2: Cài đặt Dependencies
```bash
pip install -r requirements.txt
```

### Bước 3: Chạy UI
```bash
python3 "UI Loan Approva with Tkinter.py"
```

✅ **Xong!** Giao diện sẽ mở ra sau vài giây (mô hình đang tải).

---

## 📝 Sử dụng Cơ bản

### 1. Nhập Thông tin
- Điền các trường thông tin khách hàng
- Click vào nút **(ⓘ)** bên cạnh để xem giải thích

### 2. Dự đoán
- Click **"DỰ ĐOÁN KẾT QUẢ"**
- Xem kết quả phê duyệt/từ chối

### 3. Xem Metrics
- Scroll xuống phần "HIỆU SUẤT MÔ HÌNH"
- Xem Accuracy, Precision, Recall

---

## 🎯 Ví dụ Nhanh

Khách hàng lý tưởng (PHÊ DUYỆT):
- Tuổi: 30
- Thu nhập: $80,000
- Học vấn: Thạc sĩ
- Điểm tín dụng: 800
- Sở hữu nhà: Có
- Nợ xấu: Không

Khách hàng rủi ro (TỪ CHỐI):
- Tuổi: 22
- Thu nhập: $25,000
- Học vấn: Trung học
- Điểm tín dụng: 500
- Sở hữu nhà: Không
- Nợ xấu: Có

---

## 🔧 Troubleshooting

### Lỗi: "command not found: python3"
```bash
# Dùng python thay vì python3
python "UI Loan Approva with Tkinter.py"
```

### Lỗi: "No module named 'tkinter'"
```bash
# macOS
brew install python-tk

# Ubuntu/Debian
sudo apt-get install python3-tk
```

### Lỗi: "File not found"
Đảm bảo file `CLEAN_LOAN_DATA - PROCESS.csv` nằm trong thư mục.

---

## 📚 Tài liệu Đầy đủ

- **README.md** - Hướng dẫn chi tiết
- **TOOLTIPS.md** - Danh sách tooltips
- **EXAMPLE_RESULTS.md** - Ví dụ kết quả

---

**Cần trợ giúp?** Xem [README.md](README.md) để biết thêm chi tiết!
