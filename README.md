# 🏦 Hệ thống Phê duyệt Khoản vay

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![ML](https://img.shields.io/badge/ML-Logistic%20Regression-orange.svg)
![UI](https://img.shields.io/badge/UI-Tkinter-yellow.svg)

> Mô hình Machine Learning dự đoán khả năng phê duyệt khoản vay sử dụng Logistic Regression với giao diện Tkinter thân thiện.

📖 [Quick Start](QUICK_START.md) | 📚 [Tooltips](TOOLTIPS.md) | 📊 [Examples](EXAMPLE_RESULTS.md)

---

## 📋 Mô tả

Hệ thống này sử dụng mô hình Logistic Regression được huấn luyện từ dữ liệu lịch sử để dự đoán xác suất nợ xấu của khách hàng và đưa ra quyết định phê duyệt/từ chối khoản vay.

## 🎯 Tính năng

- ✅ Mô hình Logistic Regression với Gradient Descent
- ✅ Giao diện Tkinter thân thiện, dễ sử dụng
- ✅ Dropdown boxes cho các trường phân loại (tránh lỗi nhập liệu)
- ✅ **Nút trợ giúp (ⓘ)** cho từng trường - Giải thích chi tiết
- ✅ **Hiển thị metrics mô hình** - Precision, Recall, Accuracy
- ✅ Validation và xử lý lỗi đầy đủ
- ✅ Hiển thị xác suất nợ xấu và kết quả phê duyệt



## 📦 Cài đặt

### Yêu cầu

- Python 3.7+
- numpy
- pandas
- tkinter (thường có sẵn trong Python)

### Cài đặt dependencies

```bash
pip install numpy pandas
```

## 🚀 Sử dụng

### 1. Chạy mô hình (Terminal)

Để kiểm tra mô hình và xem kết quả huấn luyện:

```bash
python3 main_cleaned.py
```

### 2. Chạy giao diện Tkinter

```bash
python3 "UI Loan Approva with Tkinter.py"
```

## 📸 Screenshots

### Giao diện Chính
*Giao diện nhập liệu với tooltips (ⓘ) cho mỗi trường*

### Kết quả Dự đoán
*Hiển thị kết quả phê duyệt và metrics mô hình*

## 📊 Cấu trúc Files

```
.
├── UI Loan Approva with Tkinter.py  # Giao diện Tkinter chính
├── main_cleaned.py                  # Mô hình ML đã refactor
├── main.py                          # Code gốc (tham khảo)
├── CLEAN_LOAN_DATA - PROCESS.csv    # Dữ liệu huấn luyện
├── requirements.txt                 # Dependencies
├── README.md                        # Hướng dẫn chính
├── QUICK_START.md                   # Hướng dẫn nhanh
├── TOOLTIPS.md                      # Danh sách tooltips
├── EXAMPLE_RESULTS.md               # Ví dụ kết quả
├── LICENSE                          # MIT License
└── .gitignore                       # Git ignore file
```


## 🎨 Hướng dẫn sử dụng UI

### ℹ️ Nút Trợ giúp (ⓘ)

Mỗi trường nhập liệu đều có **nút trợ giúp màu xanh** (ⓘ) bên cạnh. Click vào nút này để xem:
- Giải thích chi tiết về trường đó
- Ý nghĩa của các giá trị
- Tác động đến quyết định phê duyệt

**Ví dụ:**
- Click ⓘ bên cạnh "Điểm tín dụng" → Xem phân loại điểm từ "Rất kém" đến "Xuất sắc"
- Click ⓘ bên cạnh "Tỷ lệ vay/thu nhập" → Xem công thức tính và ví dụ minh họa

### Các trường nhập liệu


#### 1️⃣ Thông tin cá nhân
- **Tuổi**: 18-100
- **Giới tính**: Nữ (0) / Nam (1)
- **Học vấn**: 
  - 1: Trung học phổ thông
  - 2: Cao đẳng
  - 3: Cử nhân
  - 4: Thạc sĩ
  - 5: Tiến sĩ
- **Thu nhập**: Thu nhập hàng năm (USD)
- **Số năm kinh nghiệm**: Kinh nghiệm làm việc

#### 2️⃣ Thông tin nhà ở
- **Trạng thái nhà ở**:
  - Khác (Ở nhờ, ký túc xá...)
  - Thuê nhà
  - Nhà đang trả góp
  - Sở hữu hoàn toàn

#### 3️⃣ Thông tin khoản vay
- **Mục đích vay**:
  - Gom nợ (Vay trả nợ)
  - Y tế / Cấp cứu
  - Tiêu dùng cá nhân
  - Sửa chữa nhà cửa
  - Kinh doanh / Đầu tư
  - Giáo dục
- **Lãi suất**: Lãi suất khoản vay (%)
- **Tỷ lệ vay/thu nhập**: Tỷ lệ giữa khoản vay và thu nhập (0-1)

#### 4️⃣ Thông tin tín dụng
- **Độ dài lịch sử tín dụng**: Số năm có lịch sử tín dụng
- **Điểm tín dụng**: 300-850
- **Có nợ xấu trước đây**: Có (1) / Không (0)

### Các nút chức năng

- **DỰ ĐOÁN KẾT QUẢ** (màu xanh lá): Thực hiện dự đoán với dữ liệu đã nhập
- **RESET** (màu đỏ): Đặt lại form về giá trị mặc định

### Kết quả

Sau khi nhấn "DỰ ĐOÁN KẾT QUẢ", hệ thống sẽ hiển thị:

#### 📋 Kết quả Dự đoán
- 📊 **Xác suất nợ xấu** (%)
- ✅ **Trạng thái: PHÊ DUYỆT CHO VAY** (màu xanh) - An toàn
- ❌ **Trạng thái: TỪ CHỐI CHO VAY** (màu đỏ) - Rủi ro cao

#### 📈 Hiệu suất Mô hình (Mới!)
Thông tin về độ tin cậy của mô hình được hiển thị ngay bên dưới kết quả:

- **📊 Độ chính xác chung**: Tỷ lệ dự đoán đúng tổng thể (~89%)
  - Ví dụ: "Mô hình dự đoán đúng 89.2% trường hợp"

- **🎯 Precision (Độ tin cậy)**: Khi mô hình báo "Từ chối", xác suất đúng (~73%)
  - Ví dụ: "Khi mô hình báo 'Từ chối', đúng 72.8% trường hợp"
  - Nghĩa là: Trong 100 lần báo từ chối, khoảng 73 lần là đúng

- **🔍 Recall (Độ nhạy)**: Tỷ lệ phát hiện được khoản vay rủi ro (~83%)
  - Ví dụ: "Mô hình phát hiện được 82.5% khoản vay rủi ro"
  - Nghĩa là: Trong 100 khoản vay có rủi ro thực tế, mô hình bắt được 83 khoản

**Lợi ích**: User hiểu rõ mức độ tin cậy của kết quả dự đoán!


## 🔧 Kiến trúc Code

### `main_cleaned.py`

Class `LoanApprovalModel`:
- `__init__()`: Khởi tạo mô hình
- `load_and_split_data()`: Chia dữ liệu train/dev/test
- `prepare_xy()`: Chuẩn hóa và chuẩn bị dữ liệu
- `sigmoid()`: Hàm sigmoid
- `gradient_descent()`: Huấn luyện mô hình
- `train()`: Quy trình huấn luyện hoàn chỉnh
- `predict()`: Dự đoán batch
- `predict_single()`: Dự đoán 1 khách hàng
- `evaluate()`: Đánh giá mô hình

### `UI Loan Approva with Tkinter.py`

Class `LoanApprovalUI`:
- `__init__()`: Khởi tạo giao diện
- `load_model()`: Tải và huấn luyện mô hình
- `create_widgets()`: Tạo các thành phần UI
- `create_section_header()`: Tạo header phần
- `create_number_input()`: Tạo input số (Spinbox)
- `create_dropdown_input()`: Tạo dropdown (Combobox)
- `get_input_values()`: Lấy giá trị từ form
- `predict()`: Thực hiện dự đoán
- `reset_form()`: Reset form

## 📈 Hiệu suất Mô hình

Với cấu hình mặc định (2000 epochs, learning rate = 0.5):
- **Độ chính xác**: ~89%
- **Recall**: ~82%
- **Precision**: ~73%

## 🔍 Ví dụ

### Khách hàng mẫu (được phê duyệt)

```python
{
    'tuoi': 30,
    'gioi_tinh': 1,  # Nam
    'hoc_van': 4,  # Thạc sĩ
    'thu_nhap': 10000,
    'so_nam_kinh_nghiem': 5,
    'trang_thai_nha': 'sohuu',  # Sở hữu hoàn toàn
    'muc_dich_vay': 'giao_duc',  # Giáo dục
    'lai_suat': 1.1,
    'ti_le_vay_tren_thu_nhap': 0.14,
    'do_dai_lich_su_tin_dung': 3,
    'diem_tin_dung': 950,
    'no_xau': 0  # Không
}
```

**Kết quả**: 
- Xác suất nợ xấu: ~0.05%
- Trạng thái: ✅ PHÊ DUYỆT cho vay (An toàn)

## 🛠️ Tùy chỉnh

### Thay đổi ngưỡng quyết định

Trong `main_cleaned.py`, sửa dòng:

```python
self.threshold = 0.4  # Thay đổi giá trị này (0-1)
```

- Giá trị cao hơn → Nghiêm ngặt hơn (từ chối nhiều hơn)
- Giá trị thấp hơn → Lỏng lẻo hơn (phê duyệt nhiều hơn)

### Thay đổi tham số huấn luyện

```python
model.train(epochs=3000, lr=0.3)  # Tùy chỉnh epochs và learning rate
```

## ⚠️ Lưu ý

- Đảm bảo file `CLEAN_LOAN_DATA - PROCESS.csv` nằm cùng thư mục với các file Python
- Lần chạy đầu tiên sẽ mất vài giây để huấn luyện mô hình
- Tkinter có sẵn trong hầu hết các bản cài Python, nếu thiếu:
  ```bash
  # macOS
  brew install python-tk
  
  # Ubuntu/Debian
  sudo apt-get install python3-tk
  ```

## 📝 License

MIT License - Free to use and modify

## 👨‍💻 Tác giả

Created with ❤️ for educational purposes

---

**Cập nhật cuối**: 2025-12-25
