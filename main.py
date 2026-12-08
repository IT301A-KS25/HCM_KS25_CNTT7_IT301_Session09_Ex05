"""Chương trình menu dòng lệnh bảng thông báo Tiki. Chạy: python main.py"""
from thong_bao import make_feed, push, latest, notice_at, bench_front, bench_index

FRONT_SIZES = (10000, 20000, 40000)
INDEX_SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TIKI - THÔNG BÁO ĐƠN HÀNG =====")
    print("1. Xem các thông báo mới nhất")
    print("2. Thêm thông báo")
    print("3. Xem thông báo theo thứ tự")
    print("4. Đo so sánh với list")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    feed = make_feed()

    while True:
        show_menu()
        choice_menu = input("Chọn chức năng (1-5): ")

        match choice_menu:
            case "1":
                number_notice = input("Số thông báo: ")

                try:
                    k_notice = latest(feed, number_notice)

                    for i in range(len(k_notice)):
                        print(f"{i + 1}. {k_notice[i]}")
                except ValueError as e:
                    print(f"Lỗi: {e}")

            case "2":
                text_notice = input("Nội dung: ")

                try:
                    push(feed, text_notice)
                    print(f"Đã thêm. Có {feed.size} thông báo.")
                except ValueError as e:
                    print(f"Lỗi: {e}")

            case "3":
                i_text = input("Thứ tự: ")

                try:
                    result = notice_at(feed, i_text)

                    print(f"Thông báo thứ {i_text}: {result}")
                except ValueError as e:
                    print(f"Lỗi: {e}")

            case "4":
                print("\n===== ĐO SO SÁNH VỚI LIST =====")
                print("1. Đo thời gian thêm vào đầu")
                print("2. Đo thời gian đọc theo vị trí")
                print("3. Quay lại")

                sub_choice = input("Chọn chức năng: ").strip()

                if sub_choice == "1":
                    results = bench_front(FRONT_SIZES)

                    print("\nn | list (ms) | danh sách liên kết (ms)")
                    for n, list_ms, feed_ms in results:
                        print(f"{n} | {list_ms:.2f} | {feed_ms:.2f}")
                elif sub_choice == "2":
                    results = bench_index(INDEX_SIZES)

                    print("\nn | list (ms) | danh sách liên kết (ms)")
                    for n, list_ms, feed_ms in results:
                        print(f"{n} | {list_ms:.2f} | {feed_ms:.2f}")
                elif sub_choice == "3":
                    pass
                else:
                    print("Lựa chọn không hợp lệ.")
            case "5":
                print("Cảm ơn bạn đã mua sắm trên Tiki!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

if __name__ == "__main__":
    main()
