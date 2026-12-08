"""Chương trình menu dòng lệnh minigame Shopee. Chạy: python main.py"""
from lac_xu import make_turns, add_turn, unique_v1, unique_v2, count_turns, benchmark, parse_user_id

SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SHOPEE - MINIGAME LẮC XU =====")
    print("1. Ghi lượt tham gia")
    print("2. Danh sách người chơi")
    print("3. Số lượt của một người")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def handle_add_turn(turns):
    """Xử lý chức năng 1: ghi thêm lượt tham gia."""
    raw_id = input("Mã người dùng: ")
    try:
        user_id = add_turn(turns, raw_id)
        print(f"Đã ghi lượt của {user_id:06d}. Tổng {len(turns)} lượt.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def handle_list_players(turns):
    """Xử lý chức năng 2: chọn giải pháp và in tối đa 10 người chơi đầu tiên."""
    print("1. Giải pháp 1  2. Giải pháp 2")
    sub_choice = input("Chọn giải pháp: ").strip()

    if sub_choice == "1":
        players = unique_v1(turns)
    elif sub_choice == "2":
        players = unique_v2(turns)
    else:
        print("Lựa chọn không hợp lệ.")
        return

    if not players:
        print("0 người chơi.")
        return

    preview = ", ".join(f"{user_id:06d}" for user_id in players[:10])
    print(f"{len(players)} người chơi: {preview}")


def handle_count_turns(turns):
    """Xử lý chức năng 3: đếm số lượt của một mã người dùng."""
    raw_id = input("Mã người dùng: ")
    try:
        user_id = parse_user_id(raw_id)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return

    total = count_turns(turns, user_id)
    print(f"{user_id:06d} đã lắc {total} lượt.")


def handle_benchmark():
    """Xử lý chức năng 4: đo và so sánh thời gian chạy hai giải pháp."""
    rows = benchmark(SIZES)
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    for size, ms_v1, ms_v2 in rows:
        print(f"{size} | {ms_v1:.1f} | {ms_v2:.1f}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    turns = make_turns()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            handle_add_turn(turns)
        elif choice == "2":
            handle_list_players(turns)
        elif choice == "3":
            handle_count_turns(turns)
        elif choice == "4":
            handle_benchmark()
        elif choice == "5":
            print("Đã khóa minigame. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
