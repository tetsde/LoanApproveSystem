import numpy as np
import pandas as pd
import tkinter as tk
df = pd.read_csv("LOAN APPROVAL CLASSISFICATION DATASET/CLEAN_LOAN_DATA - PROCESS.csv")
df = df.sample(frac=1, random_state=42).reset_index(drop=True)
n = len(df)
train_end = int(0.7 * n)
dev_end   = int(0.85 * n)

train_df = df.iloc[:train_end]
dev_df   = df.iloc[train_end:dev_end]
test_df  = df.iloc[dev_end:]


feature_cols = [
        'tuoi', 'gioi_tinh', 'hoc_van', 'thu_nhap', 'so_nam_kinh_nghiem',
        'nha_o_khong_xac_dinh', 'thue_nha', 'nha_tra_gop', 'so_huu_nha',
        'vay_giao_duc', 'vay_kinh_doanh', 'vay_sua_nha', 'vay_tieu_dung',
        'vay_tra_no', 'vay_y_te', 'lai_suat', 'ti_le_vay_tren_thu_nhap',
        'do_dai_lich_su_tin_dung', 'diem_tin_dung', 'no_xau'
    ]
    
continuous_cols = [
        'tuoi', 'thu_nhap', 'so_nam_kinh_nghiem', 'lai_suat', 
        'ti_le_vay_tren_thu_nhap', 'do_dai_lich_su_tin_dung', 'diem_tin_dung'
    ]
train_means = train_df[continuous_cols].mean()
train_stds  = train_df[continuous_cols].std()
def prepare_xy(dataframe, m, s):
    df_temp = dataframe.copy()
    
    # CHUẨN HÓA TÌM NGƯỠNG TRUNG BÌNH CỦA MỖI FEATURE
    for col in continuous_cols:
        df_temp[col] = (df_temp[col] - m[col]) / (s[col] + 1e-9)

    X = df_temp[feature_cols].values
    y = df_temp['loan_status'].values.reshape(-1, 1)

    # Bias khởi tạo = 1
    bias = np.ones((X.shape[0], 1))
    X = np.concatenate([bias, X], axis=1)
    return X, y
X_train, y_train = prepare_xy(train_df, train_means, train_stds)
X_dev,   y_dev   = prepare_xy(dev_df, train_means, train_stds)
X_test,  y_test  = prepare_xy(test_df, train_means, train_stds)
def sigmoid(z):
    return 1 / (1 + np.exp(-z))
def gradient_descent(X,y,epochs = 1000,lr = 0.01):
    n_sample, n_feature = X.shape
    W = np.zeros((n_feature,1))
    for i in range(epochs):
        y_pred = sigmoid(np.dot(X,W))
        gradient = np.dot(X.T, (y_pred - y)) / n_sample
        W = W - lr * gradient
        if i % 100 == 0:
            loss = -np.mean(y * np.log(y_pred + 1e-9) + (1 - y) * np.log(1 - y_pred + 1e-9))
            print(f"Epoch {i}: Loss = {loss:.4f}")
    return W
W_optimal = gradient_descent(X_train, y_train, lr=0.5, epochs=2000)

def predict(X,W):
    z = np.dot(X,W)
    return (sigmoid(z) > 0.4).astype(int)
def evaluate_model(x_test,y_test,w):
    y_pred = predict(x_test,w)
    accuryes = np.mean(y_test == y_pred) * 100
    #1. True Positive
    tp = np.sum((y_pred == 1) & (y_test == 1))
    #2. False Positive 
    fp = np.sum((y_pred == 1 ) & (y_test == 0))
    #3. False Negavtive 
    fn = np.sum ((y_pred == 0) & (y_test == 1))
    #Độ chính xác
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0
   # 5. Recall (Nhạy)
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0
    print(f"--- ĐÁNH GIÁ MÔ HÌNH ---")
    print(f"1. Độ chính xác chung: {accuryes:.1f}%")
    print(f"2. Tỷ lệ bắt đúng khoản vay có rủi ro (Recall): {recall*100:.1f}%")
    print(f"3. Độ tin cậy lời báo (Precision): {precision*100:.1f}%")
def tune_threshold(X, y, W):

    print(f"{'Threshold':<12} | {'Precision':<10} | {'Recall':<10} | {'F1-Score':<10}")
    print("-" * 52)

    best_f1 = -1
    best_threshold = 0.5
    
    probs = sigmoid(np.dot(X, W))

    # Test THREHOLD
    for ts in np.arange(0.1, 1.0, 0.1):
        y_pred = (probs >= ts).astype(int)
        
        # 2. Tính toán các chỉ số TP, FP, FN
        tp = np.sum((y_pred == 1) & (y == 1))
        fp = np.sum((y_pred == 1) & (y == 0))
        fn = np.sum((y_pred == 0) & (y == 1))
        
        # 3. Tính Precision, Recall và F1
        precision = tp / (tp + fp) if (tp + fp) > 0 else 0
        recall = tp / (tp + fn) if (tp + fn) > 0 else 0
        f1 = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0
        
        # Lưu lại ngưỡng tốt nhất
        if f1 > best_f1:
            best_f1 = f1
            best_threshold = ts
        
        # 4. In kết quả từng dòng
        print(f"{ts:<12.1f} | {precision:<10.2f} | {recall:<10.2f} | {f1:<10.2f}")
    
    print("-" * 52)
    print(f"==> Ngưỡng tối ưu nhất: {best_threshold:.1f} (F1-Score: {best_f1:.2f})")
    
    return best_threshold

def predict_real_time(input_data, W, m, s, threshold):
    df_input = pd.DataFrame([input_data])
    continuous_cols = ['tuoi', 'thu_nhap', 'so_nam_kinh_nghiem', 'lai_suat', 
                       'ti_le_vay_tren_thu_nhap', 'do_dai_lich_su_tin_dung', 'diem_tin_dung']
    
    feature_cols = [
        'tuoi', 'gioi_tinh', 'hoc_van', 'thu_nhap', 'so_nam_kinh_nghiem',
        'nha_o_khong_xac_dinh', 'thue_nha', 'nha_tra_gop', 'so_huu_nha',
        'vay_giao_duc', 'vay_kin_doanh', 'vay_sua_nha', 'vay_tieu_dung',
        'vay_tra_no', 'vay_y_te', 'lai_suat', 'ti_le_vay_tren_thu_nhap',
        'do_dai_lich_su_tin_dung', 'diem_tin_dung', 'no_xau'
    ]
    for col in continuous_cols:
        df_input[col] = (df_input[col] - m[col]) / (s[col] + 1e-9)
    X_new = df_input[feature_cols].values
    X_new = np.insert(X_new, 0, 1, axis=1)
    
    
    probability = predict(X_new,W)
    prediction = 1 if probability >= threshold else 0

    return prediction, probability[0][0]
    
evaluate_model(X_test, y_test, W_optimal)

khach_hang_an = {
    'tuoi': 30, 'gioi_tinh': 1, 'hoc_van': 4, 'thu_nhap': 10000, 
    'so_nam_kinh_nghiem': 5, 'nha_o_khong_xac_dinh': 0, 'thue_nha': 0, 
    'nha_tra_gop': 0, 'so_huu_nha': 1, 'vay_giao_duc': 1, 
    'vay_kin_doanh': 0, 'vay_sua_nha': 0, 'vay_tieu_dung': 0,
    'vay_tra_no': 0, 'vay_y_te': 0, 'lai_suat': 1.1, 
    'ti_le_vay_tren_thu_nhap': 0.14, 'do_dai_lich_su_tin_dung': 3, 
    'diem_tin_dung': 950, 'no_xau': 0
}

# Gọi hàm dự đoán
ket_qua, xac_suat = predict_real_time(khach_hang_an, W_optimal, train_means, train_stds, 0.4)

print(f"--- KẾT QUẢ XÉT DUYỆT CỦA KHÁCH HÀNG ---")
print(f"Xác suất nợ xấu: {xac_suat*100:.2f}%")
if ket_qua == 1:
    print("Trạng thái: TỪ CHỐI cho vay (Rủi ro cao)")
else:
    print("Trạng thái: PHÊ DUYỆT cho vay (An toàn)")