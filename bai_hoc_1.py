# 1. Danh sách số dư của nhiều khách hàng khác nhau (Data Test)
balances = [5000000, 1500000000, 6000000000, 800000, 2500000000]

print("--- BÁO CÁO PHÂN HẠNG KHÁCH HÀNG ---")

# 2. Vòng lặp for để duyệt qua từng số dư trong danh sách
for balance in balances:
    # 3. Logic phân loại (Business Rules)
    if balance >= 5000000000:
        rank = "KIM CƯƠNG 💎"
    elif balance >= 1000000000:
        rank = "ƯU TIÊN ✨"
    else:
        rank = "TIÊU CHUẨN 👤"
    
    # 4. In kết quả ra màn hình
    print(f"Số dư: {balance:12} VNĐ -> Hạng: {rank}")

print("-------------------------------------")