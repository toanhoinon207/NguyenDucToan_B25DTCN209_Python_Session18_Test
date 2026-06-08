list_players = [{"player_id": "CT007", "name": "Nguyen Quang Hai", "matched": 10, "goals": 5, "assists": 4, "performance": 33, "form": "Trụ cột đội bóng"}]

def find_players(list, player_id):
    for index, player in enumerate(list):
        if player["player_id"] == player_id:
            return index
    return -1

def display_players(list):
    if len(list) == 0:
        print("\nDanh sách cầu thủ hiện đang trống!")
        return
    print("\n--- DANH SÁCH CẦU THỦ ---")
    print(f"{'Mã CT':<5} | {'Họ tên':<16} | {'Số trận':<7} | {'Bàn thắng':<9} | {"Kiến tạo":<8} | {'Điểm hiệu suất':<14} | {'Phong độ':<23}")
    print("----------------------------------------------------------------------------------------------------")
    for player in list:
        print(f"{player['player_id']:<5} | {player['name']:<16} | {player['matched']:<7} | {player['goals']:<9} | {player['assists']:<8} | {player['performance']:<14} | {player['form']:<23}")
    print("----------------------------------------------------------------------------------------------------")

def calculator_performance(matched, goals, assists):
    return (matched * 1) + (goals * 3) + (assists * 2)

def validation_matched(match):
    if 0 <= match <= 50:
        return True
    return False

def validation_goal_assist(goal, assist):
    if goal >= 0 or assist >= 0:
        return True
    return False

def get_form(performance):
    if performance >= 50:
        return "Ngôi sao đẳng cấp"
    elif performance >= 30:
        return "Trụ cột đội bóng"
    elif performance >= 15:
        return "Dự bị chiến lược"
    else:
        return "Cần thanh lý / Cho mượn"
    
def add_players(list):
    add_id = input("\nNhập mã CT mới: ").strip().upper()
    if add_id == "":
        print("Mã CT không được để trống!")
        return
    index = find_players(list, add_id)
    if index != -1:
        print("Mã CT đã tồn tại!")
        return
    name = input("Nhập họ và tên CT: ").strip().title()
    if name == "":
        print("Họ và tên CT không được để trống!")
        return
    matched = int(input("Nhập số trận thi đấu: "))
    if not validation_matched(matched):
        print("Số trận thi đấu phải là số nguyên nằm trong khoảng từ 0 đến 50!")
        return
    goals = int(input("Nhập số bàn thắng: "))
    assists = int(input("Nhập số kiến tạo: "))
    if not validation_goal_assist(goals, assists):
        print("Số bàn thắng và Số kiến tạo phải là số nguyên lớn hơn hoặc bằng 0!")
        return
    performance = calculator_performance(matched, goals, assists)
    form = get_form(performance)
    new_player = {
        "player_id": add_id,
        "name": name,
        "matched": matched,
        "goals": goals,
        "assists": assists,
        "performance": performance,
        "form": form
    }
    list.append(new_player)
    print("Đã tiếp nhận CT mới thành công!")

def update_players(list):
    update_id = input("\nNhập mã CT cần cập nhật: ").strip().upper()
    if update_id == "":
        print("Mã CT không được để trống!")
        return
    index = find_players(list, update_id)
    if index == -1:
        print("Mã CT không tồn tại!")
        return
    matched = int(input("Nhập số trận thi đấu mới: "))
    if not validation_matched(matched):
        print("Số trận thi đấu phải là số nguyên nằm trong khoảng từ 0 đến 50!")
        return
    goals = int(input("Nhập số bàn thắng mới: "))
    assists = int(input("Nhập số kiến tạo mới: "))
    if not validation_goal_assist(goals, assists):
        print("Số bàn thắng và Số kiến tạo phải là số nguyên lớn hơn hoặc bằng 0!")
        return
    performance = calculator_performance(matched, goals, assists)
    form = get_form(performance)
    list[index]['matched'] = matched
    list[index]['goals'] = goals
    list[index]['assists'] = assists
    list[index]['performance'] = performance
    list[index]['form'] = form
    print(f"Đã cập nhật cầu thủ {update_id} thành công!")

def delete_players(list):
    delete_id = input("\nNhập mã CT cần thanh lý hợp đồng: ").strip().upper()
    if delete_id == "":
        print("Mã CT không được để trống!")
        return
    index = find_players(list, delete_id)
    if index == -1:
        print("Mã CT không tồn tại!")
        return
    confirm = input("Bạn có chắc chắn muốn xóa cầu thủ này khỏi danh sách không? (Y/N): ").upper()
    if confirm == "Y":
        list.remove(list[index])
        print(f"Đã xóa CT {delete_id} thành công!")
        return

def find_player_by_name(list, name):
    result = []
    for player in list:
        if name.lower() in player["name"].lower():
            result.append(player)
    return result

def search_players(list):
    while True:
        print("""
=== TÌM KIẾM CẦU THỦ ===
1. Theo mã CT
2. Theo tên CT""")
        try:
            choose = int(input("Nhập lựa chọn: "))
            if choose == 1:
                search_id = input("\nNhập mã CT cần tìm kiếm: ").strip().upper()
                if search_id == "":
                    print("Mã CT không được để trống!")
                    return
                index = find_players(search_id)
                if index == -1:
                    print("Mã CT không tồn tại!")
                    return
                print("\n--- THÔNG TIN CẦU THỦ ---")
                print(f"{'Mã CT':<5} | {'Họ tên':<16} | {'Số trận':<7} | {'Bàn thắng':<9} | {"Kiến tạo":<8} | {'Điểm hiệu suất':<14} | {'Phong độ':<23}")
                print("----------------------------------------------------------------------------------------------------")
                print(f"{list[index]['player_id']:<5} | {list[index]['name']:<16} | {list[index]['matched']:<7} | {list[index]['goals']:<9} | {list[index]['assists']:<8} | {list[index]['performance']:<14} | {list[index]['form']:<23}")
                break
            elif choose == 2:
                name = input("\nNhập tên CT cần tìm kiếm: ").strip()
                if name == "":
                    print("Tên CT không được để trống!")
                    return
                result = find_player_by_name(list, name)
                if len(result) == 0:
                    print("Tên CT không tồn tại!")
                    return
                print("\n--- THÔNG TIN CẦU THỦ ---")
                print(f"{'Mã CT':<5} | {'Họ tên':<16} | {'Số trận':<7} | {'Bàn thắng':<9} | {"Kiến tạo":<8} | {'Điểm hiệu suất':<14} | {'Phong độ':<23}")
                print("----------------------------------------------------------------------------------------------------")
                for player in result:
                    print(f"{player['player_id']:<5} | {player['name']:<16} | {player['matched']:<7} | {player['goals']:<9} | {player['assists']:<8} | {player['performance']:<14} | {player['form']:<23}")
                print("----------------------------------------------------------------------------------------------------")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

def statistics_form(list):
    ngoi_sao = 0
    tru_cot = 0
    du_bi = 0
    thanh_ly = 0
    for player in list:
        if player['form'] == "Ngôi sao đẳng cấp":
            ngoi_sao += 1
        elif player['form'] == "Trụ cột đội bóng":
            tru_cot += 1
        elif player['form'] == "Dự bị chiến lược":
            du_bi += 1
        else:
            thanh_ly += 1
    print("\n--- THỐNG KÊ PHONG ĐỘ ---")
    print(f"Ngôi sao đẳng cấp: {ngoi_sao} CT")
    print(f"Trụ cột đội bóng: {tru_cot} CT")
    print(f"Dự bị chiến lược: {du_bi} CT")
    print(f"Cần thanh lý / cho mượn: {thanh_ly} CT")

def main():
    while True:
        print("""
=== HỆ THỐNG QUẢN LÝ CẦU THỦ ===
1. Hiển thị danh sách cầu thủ
2. Tiếp nhận cầu thủ mới
3. Cập nhật thông tin và chỉ số
4. Xóa cầu thủ (Thanh lý hợp đồng)
5. Tìm kiếm cầu thủ
6. Thống kê phân loại phong độ
7. Thoát chương trình""")
        try:
            choice = int(input("Nhập lựa chọn (1-7): "))
            if choice == 1:
                display_players(list_players)
            elif choice == 2:
                add_players(list_players)
            elif choice == 3:
                update_players(list_players)
            elif choice == 4:
                delete_players(list_players)
            elif choice == 5:
                search_players(list_players)
            elif choice == 6:
                statistics_form(list_players)
            elif choice == 7:
                print("Cảm ơn bạn đã sử dụng chương trình!")
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

main()