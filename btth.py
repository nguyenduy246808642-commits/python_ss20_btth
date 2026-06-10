ticket_db = [
    {"ticket_id": "T01", "buyer_name": "Nguyen Van A", "price": 500.0, "status": "Booked", "seat": ("A", 1)},
    {"ticket_id": "T02", "buyer_name": "Tran Thi B", "price": 300.0, "status": "Cancelled", "seat": ("B", 5)},
    {"ticket_id": "T03", "buyer_name": "Le Van C", "price": 500.0, "status": "Cancelled" , "seat": ("A", 2)}
]

required_keys = [
    "ticket_id",
    "buyer_name",
    "price",
    "status",
    "seat"
]

def display_tickets():
        for ticket in ticket_db:
            for key in required_keys:
                if key not in ticket:
                    print(f"Đang bị thiếu dữ liệu {key}") 
                    return
        if ticket_db == []:
            print("Hiện chưa có vé nào trong hệ thống")
        else:
            print("--- Danh sách vé ---")
            print(f"{'Mã vé':<5} | {'Tên khách hàng':<20} | {'Giá vé':<7} | {'Trạng thái':20} |{'Chỗ ngồi':<10} ")
            for ticket in ticket_db:
                if "Cancelled" in ticket["status"]:
                    ticket["status"] += "[ĐÃ HỦY]"
                print(
                    f"{ticket['ticket_id']:<5} |"
                    f"{ticket['buyer_name']:<21} |"
                    f"{ticket['price']:<8} |"
                    f"{ticket['status']:<20} |"
                    f"{ticket['seat'][0]}-{ticket['seat'][1]:<10} "
                )

def book_ticket():
    inp_id = input("Nhập Id: ").strip().upper()
    for id in ticket_db:
        if inp_id == id['ticket_id']:
            print("ID đã tồn tại trước đó")
            return
    inp_name = input("Nhập tên khách hàng: ").strip().upper()
    while True:
        try:
            inp_price = float(input("Nhập gái vé: "))
            if inp_price <= 0:
                print("Giá vé phải lớn hơn 0")
                continue
            break
        except ValueError:
            print("Giá vé phải nhập số")
    while True:
        try:
            inp_seat = int(input("Nhập số ghế: "))
            if inp_seat <0:
                print("Số ghế phải lớn hơn 0")
                continue
            break
        except ValueError:
            print("Phải nhập số")
    pos_seat = input("Nhập khu vực ghế: ").upper().strip()

    new_ticket = {
        'ticket_id' : inp_id,
        'buyer_name' : inp_name,
        'price' : inp_price,
        'status' : "Booked",
        "seat" : (pos_seat, pos_seat)
    }

    ticket_db.append(new_ticket)
    print("Đã thêm thành công")

def change_seat():
    flag = False
    print("--- Đổi Chỗ Ngồi ---")
    upd_id = input("Nhập mã vé cần đổi: ")
    for check in ticket_db:
        if upd_id == check['ticket_id']:
            flag = True
            break
    if not flag:
        print("Không tìm thấy mã vé")
        return
    else:
        upd_pos = input("Nhập khu vực ghế ngồi: ").upper().strip()
        while True:
            try:
                upd_seat = int(input("Nhập số ghế: "))
                if upd_seat <0:
                    print("Số ghế phải lớn hơn 0")
                    continue
                break
            except ValueError:
                print("Phải nhập số")
        check['seat'] = (upd_pos, upd_seat)
        print("Đã cập nhật thành công")

def cancel_ticket():
    print("--- HỦY VÉ ---")
    cancel_id = input("Nhập mã vé cần hủy: ").strip().upper()
    for ticket in ticket_db:
        if ticket["ticket_id"] == cancel_id:
            if ticket["status"] == "Cancelled":
                print(f"Vé {cancel_id} đã ở trạng thái Cancelled trước đó")
                return
            ticket["status"] = "Cancelled"
            print(f"Thành công: Vé {cancel_id} đã được hủy.")
            return
    print(f"Không tìm thấy vé {cancel_id}.")

def calculate_revenue():
    print("--- BÁO CÁO DOANH THU ---")

    booked_count = 0
    cancelled_count = 0
    total_revenue = 0.0

    try:
        for ticket in ticket_db:

            if ticket["status"] == "Booked":
                booked_count += 1
                total_revenue += ticket["price"]
            elif ticket["status"] == "Cancelled":
                cancelled_count += 1
    except KeyError:
        print("Lỗi: Một vé đang bị thiếu dữ liệu doanh thu.")

        print("Tổng doanh thu hợp lệ: 0.0")
        return

    print(f"Tổng số vé đã đặt: {booked_count}")
    print(f"Tổng số vé đã hủy: {cancelled_count}")
    print(f"Tổng doanh thu hợp lệ: {total_revenue}")


    
def main():
    while True:
        print("=== HỆ THỐNG QUẢN LÝ VÉ RIKKEI ESPORTS ===")
        print("1. Xem danh sách vé đã bán")
        print("2. Đặt vé mới")
        print("3. Đổi chỗ ngồi (Cập nhật vé)")
        print("4. Hủy vé")
        print("5. Báo cáo doanh thu")
        print("6. Thoát chương trình")
        print("========================================")

        choice = input("Nhập lựa chọn: ")

        match choice:
            case '1':
                display_tickets()
            case '2':
                book_ticket()
            case '3':
                change_seat()
            case '4':
                cancel_ticket()
            case '5':
                calculate_revenue()
            case '6':
                print("Kết thúc chương trình")
                break
            case _:
                print("Lựa chọn không hợp lệ")
main()