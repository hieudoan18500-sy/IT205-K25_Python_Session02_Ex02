# 1, phân tích lỗi:
# toán tử đang bị sử dụng sai là or, phải dùng and
# dò luồng thực thi với test case donor_age = 16, donor_weight = 55:
#   donor_age >= 18     => 16 >= 18 => False
#   donor_weight >= 50  => 55 >= 50 => True
#   code cũ: False or True  => True  => in ELIGIBLE => sai
#   code sửa: False and True => False => in KHÔNG ĐỦ ĐIỀU KIỆN => đúng
# khác nhau giữa and và or:
#   and: chỉ đúng khi tất cả điều kiện đều đúng
#   or: chỉ cần ít nhất 1 điều kiện đúng là đúng
# 2, sửa code:

print("--- BLOOD DONOR SCREENING SYSTEM ---")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

# Hệ thống kiểm tra điều kiện hiến máu
if donor_age >= 18 and donor_weight >= 50:
    print("ĐỦ ĐIỀU KIỆN")
elif donor_age < 18 and donor_weight < 50:
    print("KHÔNG ĐỦ ĐIỀU KIỆN - Chưa đủ 18 tuổi và cân nặng dưới 50 kg")
elif donor_age < 18:
    print("KHÔNG ĐỦ ĐIỀU KIỆN - Chưa đủ 18 tuổi")
else:
    print("KHÔNG ĐỦ ĐIỀU KIỆN - Cân nặng dưới 50 kg")
