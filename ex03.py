import re

class MemberCard:
    point_value_vnd = 1000

    def __init__(self, card_id, name):
        self.card_id = card_id
        self.name = name
        self.__points = 0
        self.__tier = "Standard"

    @property
    def points(self): return self.__points

    @property
    def tier(self): return self.__tier

    @staticmethod
    def is_valid_card_id(card_id):
        return bool(re.match(r"^RC\d{2}$", card_id))

    @classmethod
    def update_point_value(cls, new_value):
        cls.point_value_vnd = new_value

    def earn_points(self, bill_amount):
        points_earned = bill_amount // 10000
        self.__points += points_earned
        if self.__points >= 100: self.__tier = "VIP"
        return points_earned

    def redeem_points(self, points_to_use):
        if points_to_use <= 0 or points_to_use > self.__points:
            return False, 0
        self.__points -= points_to_use
        return True, points_to_use * MemberCard.point_value_vnd

def menu():
    print("\n===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====")
    print("1. Xem danh sách thẻ thành viên")
    print("2. Đăng ký thẻ mới")
    print("3. Khách mua hàng (Tích điểm)")
    print("4. Khách dùng điểm (Đổi ưu đãi)")
    print("5. Cập nhật tỷ giá quy đổi điểm (Hệ thống)")
    print("6. Thoát chương trình")

def show_all_cards(database):
    if not database: 
        print("Chưa có thẻ nào trong hệ thống!")
        return
    for card in database:
        print(f"Mã: {card.card_id} | Tên: {card.name:10} | Điểm: {card.points} | Hạng: {card.tier}")

def register_new_card(database):
    cid = input("Nhập mã thẻ: ").strip()
    if not MemberCard.is_valid_card_id(cid):
        print("Mã không hợp lệ! Vui lòng dùng định dạng RCxx.")
        return

    for card in database:
        if card.card_id == cid:
            print("Mã thẻ đã tồn tại!") 
            return

    name = input("Nhập tên khách hàng: ")
    if not name:
        print("Tên không được bỏ trống!")
        return
    database.append(MemberCard(cid, name))
    print("Đăng ký thành công!")

def earn_points_process(database):
    cid = input("Nhập mã thẻ: ")
    if not MemberCard.is_valid_card_id(cid):
        print("Mã không hợp lệ! Vui lòng dùng định dạng RCxx.")
        return

    for card in database:
        if card.card_id == cid:
            try:
                amt = int(input("Nhập tổng tiền hóa đơn: "))
                earned = card.earn_points(amt)
                print(f"Đã tích {earned} điểm. Tổng hiện tại: {card.points}. Hạng: {card.tier}")
                break
            except ValueError: 
                print("Số tiền không hợp lệ!")
                break
    else:
        print("Không tìm thấy thẻ!")
        return

def redeem_points_process(database):
    cid = input("Nhập mã thẻ: ")
    if not MemberCard.is_valid_card_id(cid):
        print("Mã không hợp lệ! Vui lòng dùng định dạng RCxx.")
        return

    for card in database:
        if card.card_id == cid:
            try:
                pts = int(input("Nhập số điểm muốn sử dụng: "))
                success, discount = card.redeem_points(pts)
                if success:
                    print(f"Đã trừ {pts} điểm. Được giảm {discount} VNĐ. Còn lại: {card.points}")
                    break
                else:
                    print(f"Không thể đổi điểm! Điểm hiện tại: {card.points}")
                    break
            except ValueError: 
                print("Số điểm không hợp lệ!")
                break
    else:
        print("Không tìm thấy thẻ!")
        return

def update_system_rate():
    print(f"Tỷ giá hiện tại: 1 điểm = {MemberCard.point_value_vnd} VNĐ")
    try:
        new_val = int(input("Nhập tỷ giá mới: "))
        MemberCard.update_point_value(new_val)
        print("Cập nhật thành công!")
    except ValueError: 
        print("Tỷ giá phải là số!")

# --- HÀM MAIN ---
def main():
    cards_database = []
    while True:
        menu()
        choice = input("Chọn chức năng: ")
        
        match choice:
            case "1": 
                show_all_cards(cards_database)
            case "2": 
                register_new_card(cards_database)
            case "3": 
                earn_points_process(cards_database)
            case "4": 
                redeem_points_process(cards_database)
            case "5": 
                update_system_rate()
            case "6": 
                print("Cảm ơn bạn đã sử dụng hệ thống thẻ thành viên Rikkei Coffee!")
                break
            case _: 
                print("Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()