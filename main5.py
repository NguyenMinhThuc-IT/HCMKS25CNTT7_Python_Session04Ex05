sum_price = 0
invoice_number = 0
most_expensive_bill = 0
client = 1

while True:
    price = int(input(f"Khách hàng {client} - Nhập giá trị hóa đơn: "))

    sum_price += price
    invoice_number += 1

    if price >= 1000000:
        most_expensive_bill += 1

    choice = input("Có muốn nhập tiếp không? (C/K): ")

    if choice == "K" or choice == "k":
        break

    client += 1

print("\n--- BÁO CÁO DOANH THU CUỐI NGÀY RIKKEI STORE ---")
print("Tổng số hóa đơn đã xử lý:", invoice_number, "hóa đơn.")
print("Tổng doanh thu ngày hôm nay:", sum_price, "VND.")
print("Số hóa đơn lớn (>= 1,000,000 VND):", most_expensive_bill, "hóa đơn.")

proportion = most_expensive_bill / invoice_number * 100
print("Tỷ lệ hóa đơn lớn đạt:", proportion, "% trên tổng số đơn hàng.")