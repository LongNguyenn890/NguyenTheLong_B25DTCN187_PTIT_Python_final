players = [
    {
        "id": "CR7",
        "name": "Ronaldo",
        "matches": 20,
        "goals": 15,
        "assists": 5,
        "points": 0,
        "award": ""
    }
]


while True:
    print("\n========== QUẢN LÝ CẦU THỦ ==========")
    print("1. Hiển thị danh sách cầu thủ")
    print("2. Thêm mới cầu thủ")
    print("3. Cập nhật thông tin cầu thủ")
    print("4. Xóa cầu thủ")
    print("5. Tìm kiếm cầu thủ")
    print("6. Sắp xếp danh sách cầu thủ")
    print("7. Thống kê cầu thủ theo danh hiệu")
    print("8. Thống kê số lượng cầu thủ theo danh hiệu")
    print("9. Hiển thị cầu thủ có nhiều và ít thành tích nhất")
    print("0. Thoát")
    print("=====================================")

    try:
        choice = int(input("Nhập lựa chọn: "))
    except ValueError:
        print("Vui lòng nhập số!")
        continue

    match choice:

        # 1. Hiển thị danh sách cầu thủ
        case 1:
            if len(players) == 0:
                print("Danh sách cầu thủ trống!")
            else:
                print("-" * 90)
                print(
                    f"{'Mã CT':<10}"
                    f"{'Tên cầu thủ':<20}"
                    f"{'Số trận':<10}"
                    f"{'Bàn thắng':<12}"
                    f"{'Kiến tạo':<10}"
                    f"{'Điểm':<10}"
                    f"{'Danh hiệu':<10}"
                )
                print("-" * 90)

                for player in players:
                    print(
                        f"{player['id']:<10}"
                        f"{player['name']:<20}"
                        f"{player['matches']:<10}"
                        f"{player['goals']:<12}"
                        f"{player['assists']:<10}"
                        f"{player['points']:<10}"
                        f"{player['award']:<10}"
                    )

                print("-" * 90)

        # 2. Thêm mới cầu thủ
        case 2:
            player_id = input("Nhập mã cầu thủ: ")

            is_exist = False

            for player in players:
                if player["id"] == player_id:
                    is_exist = True
                    break

            if is_exist:
                print("Mã cầu thủ đã tồn tại!")
            else:
                name = input("Nhập tên cầu thủ: ")
                matches = int(input("Nhập số trận: "))
                goals = int(input("Nhập số bàn thắng: "))
                assists = int(input("Nhập số kiến tạo: "))

                if matches < 0 or goals < 0 or assists < 0:
                    print("Các chỉ số phải >= 0!")
                else:
                    points = goals * 2 + assists

                    if points > 40:
                        award = "Vàng"
                    elif points > 20:
                        award = "Bạc"
                    else:
                        award = "Đồng"

                    player = {
                        "id": player_id,
                        "name": name,
                        "matches": matches,
                        "goals": goals,
                        "assists": assists,
                        "points": points,
                        "award": award
                    }

                    players.append(player)
                    print("Thêm cầu thủ thành công!")

        # 3. Cập nhật thông tin cầu thủ
        case 3:
            player_id = input("Nhập mã cầu thủ cần cập nhật: ")

            for player in players:
                if player["id"] == player_id:

                    player["goals"] = int(
                        input("Nhập số bàn thắng mới: ")
                    )

                    player["assists"] = int(
                        input("Nhập số kiến tạo mới: ")
                    )

                    player["points"] = (
                        player["goals"] * 2 +
                        player["assists"]
                    )

                    if player["points"] > 40:
                        player["award"] = "Vàng"
                    elif player["points"] > 20:
                        player["award"] = "Bạc"
                    else:
                        player["award"] = "Đồng"

                    print("Cập nhật thành công!")
                    break
            else:
                print("Không tìm thấy cầu thủ!")

        # 4. Xóa cầu thủ
        case 4:
            player_id = input("Nhập mã cầu thủ cần xóa: ")

            for player in players:
                if player["id"] == player_id:

                    confirm = input(
                        "Bạn có chắc muốn xóa? (Y/N): "
                    )

                    if confirm.upper() == "Y":
                        players.remove(player)
                        print("Xóa thành công!")
                    else:
                        print("Đã hủy xóa!")

                    break
            else:
                print("Không tìm thấy cầu thủ!")

        # 5. Tìm kiếm cầu thủ
        case 5:
            keyword = input(
                "Nhập mã hoặc tên cầu thủ: "
            ).lower()

            found = False

            for player in players:
                if (
                    keyword == player["id"].lower()
                    or keyword in player["name"].lower()
                ):
                    print("-" * 90)
                    print(
                        f"Mã: {player['id']} | "
                        f"Tên: {player['name']} | "
                        f"Số trận: {player['matches']} | "
                        f"Bàn thắng: {player['goals']} | "
                        f"Kiến tạo: {player['assists']} | "
                        f"Điểm: {player['points']} | "
                        f"Danh hiệu: {player['award']}"
                    )
                    found = True

            if not found:
                print("Không tìm thấy cầu thủ!")

        # 6. Sắp xếp danh sách cầu thủ
        case 6:
            print("1. Sắp xếp theo điểm thành tích giảm dần")
            print("2. Sắp xếp theo bàn thắng giảm dần")

            option = int(input("Chọn kiểu sắp xếp: "))

            if option == 1:
                players.sort(
                    key=lambda player: player["points"],
                    reverse=True
                )
                print("Đã sắp xếp theo điểm thành tích!")
            elif option == 2:
                players.sort(
                    key=lambda player: player["goals"],
                    reverse=True
                )
                print("Đã sắp xếp theo bàn thắng!")
            else:
                print("Lựa chọn không hợp lệ!")

        # 7. Thống kê danh hiệu
        case 7:
            gold = 0
            silver = 0
            bronze = 0

            for player in players:
                if player["award"] == "Vàng":
                    gold += 1
                elif player["award"] == "Bạc":
                    silver += 1
                else:
                    bronze += 1

            print(f"Số cầu thủ đạt Vàng: {gold}")
            print(f"Số cầu thủ đạt Bạc: {silver}")
            print(f"Số cầu thủ đạt Đồng: {bronze}")

        # 8. Thống kê số lượng cầu thủ theo danh hiệu
        case 8:
            award_count = {
                "Vàng": 0,
                "Bạc": 0,
                "Đồng": 0
            }

            for player in players:
                award_count[player["award"]] += 1

            print("THỐNG KÊ DANH HIỆU")
            for award, count in award_count.items():
                print(f"{award}: {count} cầu thủ")

        # 9. Hiển thị cầu thủ có nhiều và ít thành tích nhất
        case 9:
            if len(players) == 0:
                print("Danh sách cầu thủ trống!")
            else:
                best_player = players[0]
                worst_player = players[0]

                for player in players:
                    if player["points"] > best_player["points"]:
                        best_player = player

                    if player["points"] < worst_player["points"]:
                        worst_player = player

                print("\nCẦU THỦ CÓ THÀNH TÍCH CAO NHẤT")
                print(best_player)

                print("\nCẦU THỦ CÓ THÀNH TÍCH THẤP NHẤT")
                print(worst_player)

        # 0. Thoát
        case 0:
            print("Thoát chương trình!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")
