# Ví dụ Kết quả Hiển thị

## 📋 Kết quả đầy đủ sau khi dự đoán

Sau khi nhập đầy đủ thông tin và nhấn nút "DỰ ĐOÁN KẾT QUẢ", hệ thống sẽ hiển thị:

---

### Ví dụ 1: Kết quả PHÊ DUYỆT ✅

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
        KẾT QUẢ PHÊ DUYỆT KHOẢN VAY
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Xác suất nợ xấu: 0.05%

🟢 TRẠNG THÁI: PHÊ DUYỆT CHO VAY
Đánh giá: An toàn

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    HIỆU SUẤT MÔ HÌNH (Trên tập test)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📊 Độ chính xác chung: 89.2%
   → Mô hình dự đoán đúng 89.2% trường hợp

🎯 Precision (Độ tin cậy): 72.8%
   → Khi mô hình báo 'Từ chối', đúng 72.8% trường hợp

🔍 Recall (Độ nhạy): 82.5%
   → Mô hình phát hiện được 82.5% khoản vay rủi ro
```

**Giải thích:**
- Khách hàng có xác suất nợ xấu rất thấp (0.05%)
- Mô hình đánh giá **AN toàn** → PHÊ DUYỆT
- Kết quả hiển thị bằng **màu xanh lá** để dễ nhận biết

---

### Ví dụ 2: Kết quả TỪ CHỐI ❌

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
        KẾT QUẢ PHÊ DUYỆT KHOẢN VAY
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Xác suất nợ xấu: 78.34%

🔴 TRẠNG THÁI: TỪ CHỐI CHO VAY
Lý do: Rủi ro cao

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    HIỆU SUẤT MÔ HÌNH (Trên tập test)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📊 Độ chính xác chung: 89.2%
   → Mô hình dự đoán đúng 89.2% trường hợp

🎯 Precision (Độ tin cậy): 72.8%
   → Khi mô hình báo 'Từ chối', đúng 72.8% trường hợp

🔍 Recall (Độ nhạy): 82.5%
   → Mô hình phát hiện được 82.5% khoản vay rủi ro
```

**Giải thích:**
- Khách hàng có xác suất nợ xấu cao (78.34%)
- Mô hình đánh giá **RỦI RO cao** → TỪ CHỐI
- Kết quả hiển thị bằng **màu đỏ** để cảnh báo

---

## 📊 Giải thích các Metrics

### 1. Độ chính xác chung (Accuracy) - 89.2%

**Ý nghĩa:**
- Trong 100 dự đoán, mô hình đoán đúng 89 trường hợp

**Tầm quan trọng:**
- Cho biết hiệu suất tổng thể của mô hình
- Cao = Mô hình đáng tin cậy

**Ví dụ:**
- Mô hình test trên 1000 khách hàng
- Dự đoán đúng 892 trường hợp
- → Accuracy = 89.2%

---

### 2. Precision (Độ tin cậy) - 72.8%

**Ý nghĩa:**
- Trong 100 lần mô hình báo "TỪ CHỐI", thực tế đúng 73 lần

**Tầm quan trọng:**
- Tránh từ chối nhầm khách hàng tốt
- Cao = Ít từ chối nhầm (False Positive thấp)

**Ví dụ:**
- Mô hình báo từ chối 100 khách hàng
- Thực tế có 73 người thật sự có rủi ro
- 27 người bị từ chối nhầm
- → Precision = 73%

**Lưu ý:**
- 72.8% là mức khá tốt
- Vẫn có ~27% khách hàng tốt bị từ chối nhầm

---

### 3. Recall (Độ nhạy) - 82.5%

**Ý nghĩa:**
- Trong 100 khách hàng có rủi ro thực tế, mô hình phát hiện được 83 người

**Tầm quan trọng:**
- Tránh phê duyệt nhầm khách hàng rủi ro
- Cao = Ít bỏ sót người có rủi ro (False Negative thấp)

**Ví dụ:**
- Có 100 khách hàng thực tế sẽ nợ xấu
- Mô hình phát hiện được 83 người
- Bỏ sót 17 người (sẽ được phê duyệt nhầm)
- → Recall = 83%

**Lưu ý:**
- 82.5% là mức tốt
- Vẫn có ~17% khách hàng rủi ro bị bỏ sót

---

## 🎯 Trade-off giữa Precision và Recall

### Precision cao (Từ chối cẩn thận)
- ✅ Ít từ chối nhầm khách tốt
- ❌ Nhiều khách rủi ro bị bỏ sót

### Recall cao (Phát hiện tích cực)
- ✅ Bắt được nhiều khách rủi ro
- ❌ Nhiều khách tốt bị từ chối nhầm

### Mô hình hiện tại (Cân bằng)
- Precision: 72.8%
- Recall: 82.5%
- → Cân bằng hợp lý cho ngân hàng

---

## 💡 Cách đọc kết quả

### Khi xác suất nợ xấu < 40%
- ✅ Thường được PHÊ DUYỆT
- Khách hàng có profile tốt
- Độ tin cậy cao

### Khi xác suất nợ xấu 40-60%
- ⚠️ Vùng băn khoăn
- Cần xem xét thêm
- Có thể điều chỉnh điều kiện vay

### Khi xác suất nợ xấu > 60%
- ❌ Thường bị TỪ CHỐI
- Khách hàng có nhiều rủi ro
- Nên từ chối hoặc yêu cầu đảm bảo

---

## 📈 Ví dụ Thực tế

### Case 1: Khách hàng Lý tưởng ✨
```
Input:
- Tuổi: 35, Thu nhập: $80,000/năm
- Học vấn: Thạc sĩ
- Sở hữu nhà hoàn toàn
- Điểm tín dụng: 820
- Không có nợ xấu

Output:
- Xác suất nợ xấu: 0.02%
- Kết quả: PHÊ DUYỆT ✅
```

### Case 2: Khách hàng Rủi ro ⚠️
```
Input:
- Tuổi: 22, Thu nhập: $25,000/năm
- Học vấn: Trung học
- Thuê nhà
- Điểm tín dụng: 520
- Có lịch sử nợ xấu

Output:
- Xác suất nợ xấu: 85.67%
- Kết quả: TỪ CHỐI ❌
```

### Case 3: Khách hàng Trung bình 📊
```
Input:
- Tuổi: 28, Thu nhập: $45,000/năm
- Học vấn: Cử nhân
- Nhà đang trả góp
- Điểm tín dụng: 680
- Không có nợ xấu

Output:
- Xác suất nợ xấu: 35.40%
- Kết quả: PHÊ DUYỆT ✅
```

---

## 🔍 Lợi ích của việc hiển thị Metrics

### 1. Tăng độ tin cậy
- User biết mô hình có độ chính xác 89.2%
- Không phải "hộp đen" bí ẩn
- Minh bạch trong quyết định

### 2. Hiểu giới hạn
- Precision 72.8% → Biết có thể từ chối nhầm
- Recall 82.5% → Biết có thể bỏ sót một số
- Quyết định có cân nhắc

### 3. Đào tạo User
- Học về Machine Learning
- Hiểu cách đánh giá mô hình
- Sử dụng thông minh hơn

### 4. Yên tâm hơn
- Số liệu rõ ràng
- Không đoán mò
- Quyết định có cơ sở

---

**Cập nhật**: 2025-12-25 - Thêm hiển thị metrics Precision & Recall
