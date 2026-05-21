total_day = 0
total_revenus = 0
for day in range(1,8):
    revenus = int(input(f"nhap doanh thu ngay {day}: "))
    total_revenus += revenus
    if revenus >= 5000000 :
        total_day +=1
avg = total_revenus / 7
print(f"tong doanh thu: {total_revenus}")
print(f"Trung binh: {avg}")
print(f"ngay dat muc tieu: {total_day}")