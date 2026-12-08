#============================================================
#BÀI 1: PHÂN TÍCH DANH MỤC ĐẦU TƯ
#============================================================

#1. Khai báo danh sách tài sản 6 tháng
tai_san = [150000000, 162000000, 158000000, 170000000, 175000000, 180000000]

#2. Tính toán bằng các hàm built-in
so_thang = len(tai_san)
tong_tai_san = sum(tai_san)
trung_binh = tong_tai_san / so_thang
tai_san_cao_nhat = max(tai_san)
thang_cao_nhat = tai_san.index(tai_san_cao_nhat) + 1    
tang_truong = tai_san[5] - tai_san[0]                 

#3. In kết quả
print("===== PHÂN TÍCH DANH MỤC ĐẦU TƯ =====")
print(f"Tổng số tháng theo dõi      : {so_thang}")
print(f"Giá trị tài sản trung bình  : {trung_binh:,.0f} VND")
print(f"Tháng có tài sản cao nhất   : Tháng {thang_cao_nhat}")
print(f"Giá trị cao nhất            : {tai_san_cao_nhat:,.0f} VND")
print(f"Mức tăng trưởng (T1 - T6)   : {tang_truong:,.0f} VND")
