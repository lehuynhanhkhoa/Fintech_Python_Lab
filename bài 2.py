#============================================================
#BÀI 2: TRÍCH XUẤT DỮ LIỆU CHUỖI THỜI GIAN BẰNG SLICING
#============================================================

vic_prices = [42000, 42500, 41800, 43000, 43500, 44000, 43800, 44500, 45000, 46000]

#1. 4 phiên giao dịch đầu tiên
phien_dau = vic_prices[0:4]

#2. 4 phiên giao dịch gần nhất (dùng chỉ mục âm)
phien_cuoi = vic_prices[-4:]

#3. Các phiên ở chỉ mục chẵn (0, 2, 4, 6, 8)
phien_chan = vic_prices[0::2]

#4. So sánh giá trung bình
tb_4_phien_cuoi = sum(phien_cuoi) / len(phien_cuoi)
tb_toan_bo = sum(vic_prices) / len(vic_prices)

print("===== TRÍCH XUẤT DỮ LIỆU GIÁ CỔ PHIẾU VIC =====")
print(f"4 phiên đầu tiên     : {phien_dau}")
print(f"4 phiên gần nhất     : {phien_cuoi}")
print(f"Các phiên chỉ mục chẵn: {phien_chan}")
print()
print(f"Giá trung bình 4 phiên gần nhất : {tb_4_phien_cuoi:,.0f}")
print(f"Giá trung bình toàn bộ 10 phiên : {tb_toan_bo:,.0f}")

if tb_4_phien_cuoi > tb_toan_bo:
    print("Giá trung bình 4 phiên gần nhất LỚN HƠN trung bình toàn bộ.")
elif tb_4_phien_cuoi < tb_toan_bo:
    print("Giá trung bình 4 phiên gần nhất NHỎ HƠN trung bình toàn bộ.")
else:
    print("Hai mức trung bình BẰNG NHAU.")
