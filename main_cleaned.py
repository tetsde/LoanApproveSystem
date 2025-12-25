"""
Mô hình Phê duyệt Khoản vay - Logistic Regression
Sử dụng Gradient Descent để huấn luyện mô hình
"""

import numpy as np
import pandas as pd


class LoanApprovalModel:
    """Mô hình phê duyệt khoản vay sử dụng Logistic Regression"""
    
    def __init__(self, csv_path):
        """
        Khởi tạo mô hình
        
        Args:
            csv_path: Đường dẫn tới file CSV chứa dữ liệu huấn luyện
        """
        self.csv_path = csv_path
        self.W_optimal = None
        self.train_means = None
        self.train_stds = None
        self.threshold = 0.4
        
        # Lưu trữ metrics của mô hình
        self.accuracy = None
        self.precision = None
        self.recall = None
        
        # Các cột liên tục cần chuẩn hóa
        self.continuous_cols = [
            'tuoi', 'thu_nhap', 'so_nam_kinh_nghiem', 'lai_suat', 
            'ti_le_vay_tren_thu_nhap', 'do_dai_lich_su_tin_dung', 'diem_tin_dung'
        ]
        
        # Tất cả các đặc trưng
        self.feature_cols = [
            'tuoi', 'gioi_tinh', 'hoc_van', 'thu_nhap', 'so_nam_kinh_nghiem',
            'nha_o_khong_xac_dinh', 'thue_nha', 'nha_tra_gop', 'so_huu_nha',
            'vay_giao_duc', 'vay_kinh_doanh', 'vay_sua_nha', 'vay_tieu_dung',
            'vay_tra_no', 'vay_y_te', 'lai_suat', 'ti_le_vay_tren_thu_nhap',
            'do_dai_lich_su_tin_dung', 'diem_tin_dung', 'no_xau'
        ]
    
    def load_and_split_data(self, train_ratio=0.7, dev_ratio=0.15):
        """
        Tải và chia dữ liệu thành tập train, dev và test
        
        Args:
            train_ratio: Tỷ lệ dữ liệu huấn luyện (mặc định 70%)
            dev_ratio: Tỷ lệ dữ liệu phát triển (mặc định 15%)
        
        Returns:
            train_df, dev_df, test_df: Ba DataFrame tương ứng
        """
        df = pd.read_csv(self.csv_path)
        df = df.sample(frac=1, random_state=42).reset_index(drop=True)
        
        n = len(df)
        train_end = int(train_ratio * n)
        dev_end = int((train_ratio + dev_ratio) * n)
        
        train_df = df.iloc[:train_end]
        dev_df = df.iloc[train_end:dev_end]
        test_df = df.iloc[dev_end:]
        
        return train_df, dev_df, test_df
    
    def prepare_xy(self, dataframe):
        """
        Chuẩn bị dữ liệu X và y từ DataFrame
        
        Args:
            dataframe: DataFrame chứa dữ liệu
        
        Returns:
            X, y: Mảng numpy của đặc trưng và nhãn
        """
        df_temp = dataframe.copy()
        
        # Chuẩn hóa các cột liên tục
        for col in self.continuous_cols:
            df_temp[col] = (df_temp[col] - self.train_means[col]) / (self.train_stds[col] + 1e-9)
        
        X = df_temp[self.feature_cols].values
        y = df_temp['loan_status'].values.reshape(-1, 1)
        
        # Thêm cột bias (hệ số chặn)
        bias = np.ones((X.shape[0], 1))
        X = np.concatenate([bias, X], axis=1)
        
        return X, y
    
    @staticmethod
    def sigmoid(z):
        """Hàm sigmoid"""
        return 1 / (1 + np.exp(-np.clip(z, -500, 500)))
    
    def gradient_descent(self, X, y, epochs=1000, lr=0.01, verbose=True):
        """
        Huấn luyện mô hình sử dụng Gradient Descent
        
        Args:
            X: Ma trận đặc trưng
            y: Nhãn
            epochs: Số vòng lặp huấn luyện
            lr: Tốc độ học
            verbose: In thông tin quá trình huấn luyện
        
        Returns:
            W: Trọng số tối ưu
        """
        n_sample, n_feature = X.shape
        W = np.zeros((n_feature, 1))
        
        for i in range(epochs):
            # Dự đoán
            y_pred = self.sigmoid(np.dot(X, W))
            
            # Tính gradient
            gradient = np.dot(X.T, (y_pred - y)) / n_sample
            
            # Cập nhật trọng số
            W = W - lr * gradient
            
            # In loss mỗi 100 epochs
            if verbose and i % 100 == 0:
                loss = -np.mean(y * np.log(y_pred + 1e-9) + (1 - y) * np.log(1 - y_pred + 1e-9))
                print(f"Epoch {i}: Loss = {loss:.4f}")
        
        return W
    
    def train(self, epochs=2000, lr=0.5, verbose=True):
        """
        Huấn luyện mô hình hoàn chỉnh
        
        Args:
            epochs: Số vòng lặp huấn luyện
            lr: Tốc độ học
            verbose: In thông tin quá trình huấn luyện
        """
        # Tải và chia dữ liệu
        train_df, dev_df, test_df = self.load_and_split_data()
        
        # Tính mean và std từ tập huấn luyện
        self.train_means = train_df[self.continuous_cols].mean()
        self.train_stds = train_df[self.continuous_cols].std()
        
        # Chuẩn bị dữ liệu
        X_train, y_train = self.prepare_xy(train_df)
        self.X_test, self.y_test = self.prepare_xy(test_df)
        
        # Huấn luyện
        if verbose:
            print("Bắt đầu huấn luyện mô hình...")
        self.W_optimal = self.gradient_descent(X_train, y_train, epochs=epochs, lr=lr, verbose=verbose)
        
        if verbose:
            print("\nHoàn thành huấn luyện!")
        
        # Tự động đánh giá mô hình sau khi train
        self.evaluate(verbose=verbose)
    
    def predict(self, X):
        """
        Dự đoán nhãn
        
        Args:
            X: Ma trận đặc trưng
        
        Returns:
            Nhãn dự đoán (0 hoặc 1)
        """
        z = np.dot(X, self.W_optimal)
        return (self.sigmoid(z) > self.threshold).astype(int)
    
    def evaluate(self, X=None, y=None, verbose=True):
        """
        Đánh giá mô hình
        
        Args:
            X: Ma trận đặc trưng (nếu None, dùng tập test)
            y: Nhãn thực tế (nếu None, dùng tập test)
            verbose: In thông tin đánh giá
        """
        if X is None or y is None:
            X = self.X_test
            y = self.y_test
        
        y_pred = self.predict(X)
        accuracy = np.mean(y == y_pred) * 100
        
        # Tính các chỉ số
        tp = np.sum((y_pred == 1) & (y == 1))
        fp = np.sum((y_pred == 1) & (y == 0))
        fn = np.sum((y_pred == 0) & (y == 1))
        
        precision = tp / (tp + fp) if (tp + fp) > 0 else 0
        recall = tp / (tp + fn) if (tp + fn) > 0 else 0
        
        # Lưu trữ metrics
        self.accuracy = accuracy
        self.precision = precision
        self.recall = recall
        
        if verbose:
            print(f"\n--- ĐÁNH GIÁ MÔ HÌNH ---")
            print(f"Độ chính xác chung: {accuracy:.1f}%")
            print(f"Recall (Nhạy): {recall*100:.1f}%")
            print(f"Precision (Độ tin cậy): {precision*100:.1f}%")
        
        return accuracy, precision, recall
    
    def predict_single(self, input_data):
        """
        Dự đoán cho một khách hàng
        
        Args:
            input_data: Dictionary chứa thông tin khách hàng
        
        Returns:
            prediction: Kết quả dự đoán (0: Phê duyệt, 1: Từ chối)
            probability: Xác suất nợ xấu
        """
        df_input = pd.DataFrame([input_data])
        
        # Chuẩn hóa các cột liên tục
        for col in self.continuous_cols:
            df_input[col] = (df_input[col] - self.train_means[col]) / (self.train_stds[col] + 1e-9)
        
        # Chuẩn bị dữ liệu đầu vào
        X_new = df_input[self.feature_cols].values
        X_new = np.insert(X_new, 0, 1, axis=1)
        
        # Dự đoán
        prob = self.sigmoid(np.dot(X_new, self.W_optimal))
        prediction = 1 if prob[0][0] >= self.threshold else 0
        
        return prediction, prob[0][0]


# Chạy và huấn luyện mô hình
if __name__ == "__main__":
    # Khởi tạo mô hình
    model = LoanApprovalModel("CLEAN_LOAN_DATA - PROCESS.csv")
    
    # Huấn luyện
    model.train(epochs=2000, lr=0.5, verbose=True)
    
    # Đánh giá
    model.evaluate()
    
    # Kiểm tra với khách hàng mẫu
    print("\n" + "="*50)
    print("KIỂM TRA VỚI KHÁCH HÀNG MẪU")
    print("="*50)
    
    khach_hang_mau = {
        'tuoi': 30, 
        'gioi_tinh': 1,  # Nam
        'hoc_van': 4,  # Thạc sĩ
        'thu_nhap': 10000, 
        'so_nam_kinh_nghiem': 5,
        'nha_o_khong_xac_dinh': 0,
        'thue_nha': 0, 
        'nha_tra_gop': 0,
        'so_huu_nha': 1,  # Sở hữu hoàn toàn
        'vay_giao_duc': 1,  # Vay giáo dục
        'vay_kinh_doanh': 0,
        'vay_sua_nha': 0,
        'vay_tieu_dung': 0,
        'vay_tra_no': 0,
        'vay_y_te': 0,
        'lai_suat': 1.1, 
        'ti_le_vay_tren_thu_nhap': 0.14,
        'do_dai_lich_su_tin_dung': 3,
        'diem_tin_dung': 950,
        'no_xau': 0
    }
    
    ket_qua, xac_suat = model.predict_single(khach_hang_mau)
    
    print(f"\nXác suất nợ xấu: {xac_suat*100:.2f}%")
    if ket_qua == 1:
        print("Trạng thái: ❌ TỪ CHỐI cho vay (Rủi ro cao)")
    else:
        print("Trạng thái: ✅ PHÊ DUYỆT cho vay (An toàn)")
