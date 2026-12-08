#============================================================
#BÀI 3: SỬA LỖI DỮ LIỆU & PHÁT TÍN HIỆU CẢNH BÁO
#============================================================

vnm_prices = [68000, 68500, 0, 69000, 70000]  

print("Dữ liệu ban đầu (bị lỗi):", vnm_prices)

#1. Đính chính giá phiên thứ 3 (index 2) thành 68200
vnm_prices[2] = 68200
print("Sau khi sửa phiên thứ 3  :", vnm_prices)

#2. Cập nhật 2 phiên cuối cùng bằng Slicing Assignment
vnm_prices[3:5] = [69500, 71000]
print("Sau khi cập nhật 2 phiên cuối:", vnm_prices)

#3. Kiểm tra ngưỡng chốt lời
nguong = 70000
gia_cuoi = vnm_prices[-1]          
print()
if gia_cuoi >= nguong:
    print("CẢNH BÁO: Giá đã đạt mục tiêu Chốt lời!")
else:
    print("TIẾP TỤC NẮM GIỮ")
