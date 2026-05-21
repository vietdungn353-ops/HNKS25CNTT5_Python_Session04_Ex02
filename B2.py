sum = 0
flag = True
count = 0
for day in range(1, 8):
    revenue = float(input(f"Nhập doanh thu Ngày {day}: "))
    sum += revenue
    if flag and sum > 5_000_000:
        count = day
        flag = False

avg_revenue = sum/7

print("--- BÁO CÁO DOANH THU TUẦN RIKKEI STORE ---")
print(f"Tổng doanh thu cả tuần: {sum} VNĐ")
print(f"Doanh thu trung bình mỗi ngày: {avg_revenue} VNĐ")
print(f"Số ngày đạt doanh thu mục tiêu (>= 5_000_000 VNĐ): {count} ngày")