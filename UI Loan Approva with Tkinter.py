"""
Giao diện Tkinter cho Mô hình Phê duyệt Khoản vay
"""

import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np
import pandas as pd
from main_cleaned import LoanApprovalModel


class LoanApprovalUI:
    """Giao diện người dùng cho mô hình phê duyệt khoản vay"""
    
    def __init__(self, root):
        """
        Khởi tạo giao diện
        
        Args:
            root: Cửa sổ Tkinter root
        """
        self.root = root
        self.root.title("Hệ thống Phê duyệt Khoản vay")
        self.root.geometry("850x1000")
        self.root.configure(bg="#f0f0f0")
        
        # Load mô hình
        self.model = None
        self.load_model()
        
        # Dictionary chứa chú thích cho mỗi feature
        self.tooltips = {
            'tuoi': 'Tuổi của khách hàng (18-100 tuổi).\n\nKhách hàng trẻ có thể có ít kinh nghiệm tài chính, trong khi khách hàng lớn tuổi có nhiều kinh nghiệm hơn nhưng cũng có rủi ro sức khỏe.',
            
            'gioi_tinh': 'Giới tính của khách hàng.\n\n• Nữ (0)\n• Nam (1)\n\nThông tin này được sử dụng cho phân tích thống kê, không phân biệt đối xử trong quyết định.',
            
            'hoc_van': 'Trình độ học vấn cao nhất của khách hàng.\n\n• 1: Trung học phổ thông\n• 2: Cao đẳng\n• 3: Cử nhân\n• 4: Thạc sĩ\n• 5: Tiến sĩ\n\nHọc vấn cao thường liên quan đến thu nhập ổn định và khả năng trả nợ tốt hơn.',
            
            'thu_nhap': 'Thu nhập hàng năm của khách hàng (USD).\n\nThu nhập cao hơn thường cho thấy khả năng trả nợ tốt hơn. Đây là yếu tố quan trọng nhất trong việc đánh giá khả năng trả nợ.',
            
            'so_nam_kinh_nghiem': 'Số năm kinh nghiệm làm việc của khách hàng.\n\nKinh nghiệm làm việc lâu năm cho thấy sự ổn định trong công việc và thu nhập, giảm rủi ro mất việc làm.',
            
            'trang_thai_nha': 'Tình trạng sở hữu nhà ở của khách hàng.\n\n• Khác: Ở nhờ, ký túc xá, v.v.\n• Thuê nhà: Không sở hữu\n• Nhà đang trả góp: Có khoản vay mua nhà\n• Sở hữu hoàn toàn: Đã trả hết nợ mua nhà\n\nSở hữu nhà hoàn toàn cho thấy tài sản đảm bảo và khả năng tài chính tốt.',
            
            'muc_dich_vay': 'Mục đích sử dụng khoản vay.\n\n• Gom nợ: Vay để trả nợ cũ (rủi ro cao)\n• Y tế: Chi phí y tế khẩn cấp\n• Tiêu dùng: Mua sắm cá nhân\n• Sửa nhà: Cải tạo, sửa chữa\n• Kinh doanh: Đầu tư kinh doanh\n• Giáo dục: Học phí, đào tạo\n\nMỗi mục đích có mức rủi ro khác nhau.',
            
            'lai_suat': 'Lãi suất khoản vay (% hàng năm).\n\nLãi suất cao thường áp dụng cho khách hàng có rủi ro cao. Nếu ngân hàng đưa ra lãi suất cao, có thể khách hàng đã được đánh giá có rủi ro.',
            
            'ti_le_vay_tren_thu_nhap': 'Tỷ lệ giữa khoản vay và thu nhập hàng năm (0-1).\n\nVí dụ: Vay $10,000 với thu nhập $50,000 → Tỷ lệ = 0.2\n\nTỷ lệ cao (>0.4) cho thấy gánh nặng nợ lớn, khả năng trả nợ thấp.',
            
            'do_dai_lich_su_tin_dung': 'Số năm có lịch sử tín dụng (vay, thẻ tín dụng, v.v.).\n\nLịch sử tín dụng dài cho thấy kinh nghiệm quản lý nợ và được ngân hàng tin tưởng hơn.',
            
            'diem_tin_dung': 'Điểm tín dụng (Credit Score) từ 300-850.\n\n• 300-579: Rất kém\n• 580-669: Kém\n• 670-739: Khá\n• 740-799: Tốt\n• 800-850: Xuất sắc\n\nĐiểm cao cho thấy lịch sử trả nợ tốt và rủi ro thấp.',
            
            'no_xau': 'Khách hàng có lịch sử nợ xấu trước đây không?\n\n• Không (0): Chưa từng nợ xấu\n• Có (1): Đã từng nợ xấu\n\nNợ xấu là yếu tố tăng rủi ro rất lớn trong quyết định cho vay.'
        }
        
        # Tạo giao diện
        self.create_widgets()
    
    def load_model(self):
        """Tải và huấn luyện mô hình"""
        try:
            print("Đang tải mô hình...")
            self.model = LoanApprovalModel("CLEAN_LOAN_DATA - PROCESS.csv")
            self.model.train(epochs=2000, lr=0.5, verbose=False)
            print("Mô hình đã được tải thành công!")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể tải mô hình: {str(e)}")
    
    def create_widgets(self):
        """Tạo các widgets cho giao diện"""
        
        # Tiêu đề
        title_frame = tk.Frame(self.root, bg="#2c3e50", height=80)
        title_frame.pack(fill=tk.X, pady=(0, 20))
        
        title_label = tk.Label(
            title_frame,
            text="HỆ THỐNG PHÊ DUYỆT KHOẢN VAY",
            font=("Arial", 20, "bold"),
            fg="white",
            bg="#2c3e50"
        )
        title_label.pack(pady=20)
        
        # Frame chính chứa form
        main_frame = tk.Frame(self.root, bg="#f0f0f0")
        main_frame.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)
        
        # Canvas và Scrollbar
        canvas = tk.Canvas(main_frame, bg="#f0f0f0", highlightthickness=0)
        scrollbar = ttk.Scrollbar(main_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="#f0f0f0")
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Dictionary lưu trữ các input widgets
        self.inputs = {}
        
        # ===== THÔNG TIN CÁ NHÂN =====
        self.create_section_header(scrollable_frame, "THÔNG TIN CÁ NHÂN", 0)
        
        # Tuổi
        self.create_number_input(scrollable_frame, "Tuổi:", "tuoi", 1, 18, 100, 30)
        
        # Giới tính
        self.create_dropdown_input(
            scrollable_frame, 
            "Giới tính:", 
            "gioi_tinh", 
            2,
            [("Nữ", 0), ("Nam", 1)],
            default_value=1
        )
        
        # Học vấn
        self.create_dropdown_input(
            scrollable_frame,
            "Học vấn:",
            "hoc_van",
            3,
            [
                ("Trung học phổ thông", 1),
                ("Cao đẳng", 2),
                ("Cử nhân", 3),
                ("Thạc sĩ", 4),
                ("Tiến sĩ", 5)
            ],
            default_value=3
        )
        
        # Thu nhập
        self.create_number_input(scrollable_frame, "Thu nhập (USD/năm):", "thu_nhap", 4, 0, 1000000, 50000)
        
        # Số năm kinh nghiệm
        self.create_number_input(scrollable_frame, "Số năm kinh nghiệm:", "so_nam_kinh_nghiem", 5, 0, 50, 5)
        
        # ===== THÔNG TIN NHÀ Ở =====
        self.create_section_header(scrollable_frame, "THÔNG TIN NHÀ Ở", 6)
        
        # Trạng thái nhà ở
        self.create_dropdown_input(
            scrollable_frame,
            "Trạng thái nhà ở:",
            "trang_thai_nha",
            7,
            [
                ("Khác (Ở nhờ, ký túc xá...)", "khac"),
                ("Thuê nhà", "thue"),
                ("Nhà đang trả góp", "tragop"),
                ("Sở hữu hoàn toàn", "sohuu")
            ],
            default_value="sohuu"
        )
        
        # ===== THÔNG TIN KHOẢN VAY =====
        self.create_section_header(scrollable_frame, "THÔNG TIN KHOẢN VAY", 8)
        
        # Mục đích vay
        self.create_dropdown_input(
            scrollable_frame,
            "Mục đích vay:",
            "muc_dich_vay",
            9,
            [
                ("Gom nợ (Vay trả nợ)", "tra_no"),
                ("Y tế / Cấp cứu", "y_te"),
                ("Tiêu dùng cá nhân", "tieu_dung"),
                ("Sửa chữa nhà cửa", "sua_nha"),
                ("Kinh doanh / Đầu tư", "kinh_doanh"),
                ("Giáo dục", "giao_duc")
            ],
            default_value="giao_duc"
        )
        
        # Lãi suất
        self.create_number_input(scrollable_frame, "Lãi suất (%):", "lai_suat", 10, 0, 30, 5.0, increment=0.1)
        
        # Tỷ lệ vay trên thu nhập
        self.create_number_input(
            scrollable_frame, 
            "Tỷ lệ vay/thu nhập:", 
            "ti_le_vay_tren_thu_nhap", 
            11, 
            0, 
            1, 
            0.2, 
            increment=0.01
        )
        
        # ===== THÔNG TIN TÍN DỤNG =====
        self.create_section_header(scrollable_frame, "THÔNG TIN TÍN DỤNG", 12)
        
        # Độ dài lịch sử tín dụng
        self.create_number_input(
            scrollable_frame, 
            "Độ dài lịch sử tín dụng (năm):", 
            "do_dai_lich_su_tin_dung", 
            13, 
            0, 
            50, 
            5
        )
        
        # Điểm tín dụng
        self.create_number_input(scrollable_frame, "Điểm tín dụng:", "diem_tin_dung", 14, 300, 850, 700)
        
        # Nợ xấu
        self.create_dropdown_input(
            scrollable_frame,
            "Có nợ xấu trước đây:",
            "no_xau",
            15,
            [("Không", 0), ("Có", 1)],
            default_value=0
        )
        
        # Pack canvas và scrollbar
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # ===== BUTTONS =====
        button_frame = tk.Frame(self.root, bg="#f0f0f0")
        button_frame.pack(pady=20)
        
        # Nút Dự đoán
        predict_btn = tk.Button(
            button_frame,
            text="DỰ ĐOÁN KẾT QUẢ",
            font=("Arial", 14, "bold"),
            bg="#27ae60",
            fg="black",
            width=20,
            height=2,
            command=self.predict,
            cursor="hand2"
        )
        predict_btn.pack(side=tk.LEFT, padx=10)
        
        # Nút Reset
        reset_btn = tk.Button(
            button_frame,
            text="RESET",
            font=("Arial", 14, "bold"),
            bg="#e74c3c",
            fg="black",
            width=20,
            height=2,
            command=self.reset_form,
            cursor="hand2"
        )
        reset_btn.pack(side=tk.LEFT, padx=10)
        
        # ===== KẾT QUẢ =====
        self.result_frame = tk.Frame(self.root, bg="#f0f0f0")
        self.result_frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
        
        # Tạo canvas và scrollbar cho kết quả
        result_canvas = tk.Canvas(self.result_frame, bg="#f0f0f0", highlightthickness=0, height=200)
        result_scrollbar = ttk.Scrollbar(self.result_frame, orient="vertical", command=result_canvas.yview)
        
        # Tạo Text widget thay vì Label
        self.result_text = tk.Text(
            result_canvas,
            font=("Arial", 11),
            bg="#f0f0f0",
            fg="#2c3e50",
            wrap=tk.WORD,
            height=12,
            state=tk.DISABLED,
            relief=tk.FLAT
        )
        
        # Pack scrollbar và canvas
        result_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        result_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Đặt text widget vào canvas
        result_canvas.create_window((0, 0), window=self.result_text, anchor="nw", width=750)
        result_canvas.configure(yscrollcommand=result_scrollbar.set)
        
        # Update scroll region
        self.result_text.bind("<Configure>", 
            lambda e: result_canvas.configure(scrollregion=result_canvas.bbox("all"))
        )
    
    def create_section_header(self, parent, text, row):
        """Tạo header cho mỗi phần"""
        header = tk.Label(
            parent,
            text=text,
            font=("Arial", 14, "bold"),
            bg="#34495e",
            fg="white",
            pady=10
        )
        header.grid(row=row, column=0, columnspan=3, sticky="ew", pady=(10, 5))
    
    def show_tooltip(self, key):
        """Hiển thị chú thích cho feature"""
        tooltip_text = self.tooltips.get(key, "Không có thông tin")
        messagebox.showinfo("Giải thích", tooltip_text)
    
    def create_number_input(self, parent, label_text, key, row, min_val, max_val, default, increment=1):
        """Tạo input số với Spinbox"""
        # Frame chứa label và nút help
        label_frame = tk.Frame(parent, bg="#f0f0f0")
        label_frame.grid(row=row, column=0, sticky="w", padx=20, pady=8)
        
        label = tk.Label(
            label_frame,
            text=label_text,
            font=("Arial", 11),
            bg="#f0f0f0",
            anchor="w"
        )
        label.pack(side=tk.LEFT)
        
        # Nút help (!)
        help_btn = tk.Button(
            label_frame,
            text="ⓘ",
            font=("Arial", 10, "bold"),
            bg="#3498db",
            fg="white",
            width=2,
            height=1,
            relief=tk.FLAT,
            cursor="hand2",
            command=lambda: self.show_tooltip(key)
        )
        help_btn.pack(side=tk.LEFT, padx=5)
        
        spinbox = tk.Spinbox(
            parent,
            from_=min_val,
            to=max_val,
            increment=increment,
            font=("Arial", 11),
            width=30
        )
        spinbox.delete(0, tk.END)
        spinbox.insert(0, default)
        spinbox.grid(row=row, column=1, sticky="w", padx=20, pady=8)
        
        self.inputs[key] = spinbox
    
    def create_dropdown_input(self, parent, label_text, key, row, options, default_value):
        """Tạo dropdown (Combobox)"""
        # Frame chứa label và nút help
        label_frame = tk.Frame(parent, bg="#f0f0f0")
        label_frame.grid(row=row, column=0, sticky="w", padx=20, pady=8)
        
        label = tk.Label(
            label_frame,
            text=label_text,
            font=("Arial", 11),
            bg="#f0f0f0",
            anchor="w"
        )
        label.pack(side=tk.LEFT)
        
        # Nút help (!)
        help_btn = tk.Button(
            label_frame,
            text="ⓘ",
            font=("Arial", 10, "bold"),
            bg="#3498db",
            fg="white",
            width=2,
            height=1,
            relief=tk.FLAT,
            cursor="hand2",
            command=lambda: self.show_tooltip(key)
        )
        help_btn.pack(side=tk.LEFT, padx=5)
        
        # Tạo combobox
        combo = ttk.Combobox(
            parent,
            font=("Arial", 11),
            width=28,
            state="readonly"
        )
        
        # Set options
        combo['values'] = [opt[0] for opt in options]
        
        # Set default
        default_idx = next((i for i, opt in enumerate(options) if opt[1] == default_value), 0)
        combo.current(default_idx)
        
        combo.grid(row=row, column=1, sticky="w", padx=20, pady=8)
        
        # Lưu cả combobox và mapping
        self.inputs[key] = {
            'widget': combo,
            'mapping': {opt[0]: opt[1] for opt in options}
        }
    
    def get_input_values(self):
        """Lấy tất cả giá trị từ form"""
        try:
            # Lấy giá trị cơ bản
            tuoi = int(self.inputs['tuoi'].get())
            gioi_tinh = self.inputs['gioi_tinh']['mapping'][self.inputs['gioi_tinh']['widget'].get()]
            hoc_van = self.inputs['hoc_van']['mapping'][self.inputs['hoc_van']['widget'].get()]
            thu_nhap = float(self.inputs['thu_nhap'].get())
            so_nam_kinh_nghiem = int(self.inputs['so_nam_kinh_nghiem'].get())
            
            # Trạng thái nhà ở
            trang_thai = self.inputs['trang_thai_nha']['mapping'][self.inputs['trang_thai_nha']['widget'].get()]
            nha_o_khong_xac_dinh = 1 if trang_thai == "khac" else 0
            thue_nha = 1 if trang_thai == "thue" else 0
            nha_tra_gop = 1 if trang_thai == "tragop" else 0
            so_huu_nha = 1 if trang_thai == "sohuu" else 0
            
            # Mục đích vay
            muc_dich = self.inputs['muc_dich_vay']['mapping'][self.inputs['muc_dich_vay']['widget'].get()]
            vay_giao_duc = 1 if muc_dich == "giao_duc" else 0
            vay_kinh_doanh = 1 if muc_dich == "kinh_doanh" else 0
            vay_sua_nha = 1 if muc_dich == "sua_nha" else 0
            vay_tieu_dung = 1 if muc_dich == "tieu_dung" else 0
            vay_tra_no = 1 if muc_dich == "tra_no" else 0
            vay_y_te = 1 if muc_dich == "y_te" else 0
            
            # Thông tin khoản vay
            lai_suat = float(self.inputs['lai_suat'].get())
            ti_le_vay_tren_thu_nhap = float(self.inputs['ti_le_vay_tren_thu_nhap'].get())
            
            # Thông tin tín dụng
            do_dai_lich_su_tin_dung = int(self.inputs['do_dai_lich_su_tin_dung'].get())
            diem_tin_dung = int(self.inputs['diem_tin_dung'].get())
            no_xau = self.inputs['no_xau']['mapping'][self.inputs['no_xau']['widget'].get()]
            
            # Tạo dictionary
            input_data = {
                'tuoi': tuoi,
                'gioi_tinh': gioi_tinh,
                'hoc_van': hoc_van,
                'thu_nhap': thu_nhap,
                'so_nam_kinh_nghiem': so_nam_kinh_nghiem,
                'nha_o_khong_xac_dinh': nha_o_khong_xac_dinh,
                'thue_nha': thue_nha,
                'nha_tra_gop': nha_tra_gop,
                'so_huu_nha': so_huu_nha,
                'vay_giao_duc': vay_giao_duc,
                'vay_kinh_doanh': vay_kinh_doanh,
                'vay_sua_nha': vay_sua_nha,
                'vay_tieu_dung': vay_tieu_dung,
                'vay_tra_no': vay_tra_no,
                'vay_y_te': vay_y_te,
                'lai_suat': lai_suat,
                'ti_le_vay_tren_thu_nhap': ti_le_vay_tren_thu_nhap,
                'do_dai_lich_su_tin_dung': do_dai_lich_su_tin_dung,
                'diem_tin_dung': diem_tin_dung,
                'no_xau': no_xau
            }
            
            return input_data
            
        except Exception as e:
            messagebox.showerror("Lỗi", f"Lỗi khi đọc dữ liệu: {str(e)}")
            return None
    
    def predict(self):
        """Thực hiện dự đoán"""
        if self.model is None:
            messagebox.showerror("Lỗi", "Mô hình chưa được tải!")
            return
        
        # Lấy dữ liệu đầu vào
        input_data = self.get_input_values()
        if input_data is None:
            return
        
        try:
            # Dự đoán
            ket_qua, xac_suat = self.model.predict_single(input_data)
            
            # Hiển thị kết quả
            result_text = f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
            result_text += f"        KẾT QUẢ PHÊ DUYỆT KHOẢN VAY\n"
            result_text += f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
            result_text += f"Xác suất nợ xấu: {xac_suat*100:.2f}%\n\n"
            
            if ket_qua == 1:
                result_text += "TRẠNG THÁI: TỪ CHỐI CHO VAY\n"
                result_text += "Lý do: Rủi ro cao\n\n"
                text_color = "#e74c3c"
            else:
                result_text += "TRẠNG THÁI: PHÊ DUYỆT CHO VAY\n"
                result_text += "Đánh giá: An toàn\n\n"
                text_color = "#27ae60"
            
            # Thêm thông tin về hiệu suất mô hình
            result_text += f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
            result_text += f"    HIỆU SUẤT MÔ HÌNH (Trên tập test)\n"
            result_text += f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
            
            if self.model.accuracy is not None:
                result_text += f"Độ chính xác chung: {self.model.accuracy:.1f}%\n"
                result_text += f"   → Mô hình dự đoán đúng {self.model.accuracy:.1f}% trường hợp\n\n"
            
            if self.model.precision is not None:
                result_text += f"Precision (Độ tin cậy): {self.model.precision*100:.1f}%\n"
                result_text += f"   → Khi mô hình báo 'Từ chối', đúng {self.model.precision*100:.1f}% trường hợp\n\n"
            
            if self.model.recall is not None:
                result_text += f"Recall (Độ nhạy): {self.model.recall*100:.1f}%\n"
                result_text += f"   → Mô hình phát hiện được {self.model.recall*100:.1f}% khoản vay rủi ro\n"
            
            # Cập nhật Text widget
            self.result_text.config(state=tk.NORMAL)
            self.result_text.delete(1.0, tk.END)
            self.result_text.insert(1.0, result_text)
            self.result_text.tag_add("status", "5.0", "7.0")
            self.result_text.tag_config("status", foreground=text_color, font=("Arial", 11, "bold"))
            self.result_text.config(state=tk.DISABLED)
            
        except Exception as e:
            messagebox.showerror("Lỗi", f"Lỗi khi dự đoán: {str(e)}")
    
    def reset_form(self):
        """Reset form về giá trị mặc định"""
        # Reset các spinbox
        self.inputs['tuoi'].delete(0, tk.END)
        self.inputs['tuoi'].insert(0, 30)
        
        self.inputs['thu_nhap'].delete(0, tk.END)
        self.inputs['thu_nhap'].insert(0, 50000)
        
        self.inputs['so_nam_kinh_nghiem'].delete(0, tk.END)
        self.inputs['so_nam_kinh_nghiem'].insert(0, 5)
        
        self.inputs['lai_suat'].delete(0, tk.END)
        self.inputs['lai_suat'].insert(0, 5.0)
        
        self.inputs['ti_le_vay_tren_thu_nhap'].delete(0, tk.END)
        self.inputs['ti_le_vay_tren_thu_nhap'].insert(0, 0.2)
        
        self.inputs['do_dai_lich_su_tin_dung'].delete(0, tk.END)
        self.inputs['do_dai_lich_su_tin_dung'].insert(0, 5)
        
        self.inputs['diem_tin_dung'].delete(0, tk.END)
        self.inputs['diem_tin_dung'].insert(0, 700)
        
        # Reset các combobox
        self.inputs['gioi_tinh']['widget'].current(1)
        self.inputs['hoc_van']['widget'].current(2)
        self.inputs['trang_thai_nha']['widget'].current(3)
        self.inputs['muc_dich_vay']['widget'].current(5)
        self.inputs['no_xau']['widget'].current(0)
        
        # Xóa kết quả
        self.result_text.config(state=tk.NORMAL)
        self.result_text.delete(1.0, tk.END)
        self.result_text.config(state=tk.DISABLED)


# Chạy ứng dụng
if __name__ == "__main__":
    root = tk.Tk()
    app = LoanApprovalUI(root)
    root.mainloop()
