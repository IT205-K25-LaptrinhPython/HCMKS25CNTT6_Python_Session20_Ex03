import logging
import sys
import os

current_dir = os.path.dirname(os.path.abspath(__file__))
log_file_path = os.path.join(current_dir, 'tournament_app.log')

logging.basicConfig(
    filename=log_file_path,
    level=logging.INFO,
    format='[%(asctime)s] - [%(levelname)s] - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

matches = [
    {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 1,
        "status": "Completed"
    },
    {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
]

def display_matches(match_list):
    """
    Hiển thị danh sách các trận đấu và kết quả dưới dạng bảng.

    Args:
        match_list (list): Danh sách chứa các dictionary lưu thông tin từng trận đấu.

    Returns:
        None
    """
    logging.info("User viewed the match list.")
    
    if not match_list:
        print("\nHiện chưa có trận đấu nào trong hệ thống.")
        return

    print("\n--- LỊCH THI ĐẤU & KẾT QUẢ ---")
    print(f"{'Mã trận':<10} | {'Đội A':<15} | {'Đội B':<15} | {'Tỷ số':<7} | {'Trạng thái'}")
    print("-" * 70)
    
    for match in match_list:
        try:
            match_id = match["match_id"]
            team_a = match["team_a"]
            team_b = match["team_b"]
            score_a = match["score_a"]
            score_b = match["score_b"]
            status = match["status"]
            score_str = f"{score_a}-{score_b}"
            print(f"{match_id:<10} | {team_a:<15} | {team_b:<15} | {score_str:<7} | {status}")
        except KeyError as e:
            logging.error(f"Missing data key in match record: {e}")
            print(f"Lỗi: Trận đấu bị thiếu dữ liệu ({e}). Bỏ qua hiển thị.")

def add_match(match_list):
    """
    Thêm một trận đấu mới vào hệ thống, có kiểm tra tính hợp lệ của dữ liệu (không bỏ trống, không trùng lặp mã).

    Args:
        match_list (list): Danh sách các trận đấu hiện tại trong hệ thống.

    Returns:
        None
    """
    print("\n--- THÊM TRẬN ĐẤU MỚI ---")
    match_id = input("Nhập mã trận đấu: ").strip()
    
    if not match_id:
        print("\nMã trận đấu không được để trống.")
        logging.warning("User tried to add a match with empty match ID.")
        return

    for match in match_list:
        if match.get("match_id") == match_id:
            print(f"\nLỗi: Mã trận đấu {match_id} đã tồn tại.")
            logging.warning(f"Match ID {match_id} already exists.")
            return

    team_a = input("Nhập tên Đội A: ").strip()
    team_b = input("Nhập tên Đội B: ").strip()

    if not team_a or not team_b:
        print("\nTên đội không được để trống.")
        logging.warning("User tried to add a match with empty team name.")
        return

    new_match = {
        "match_id": match_id,
        "team_a": team_a,
        "team_b": team_b,
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
    match_list.append(new_match)
    print(f"\nThành công: Đã thêm trận đấu {match_id}.")
    logging.info(f"Match {match_id} added successfully")

def get_valid_score(prompt):
    """
    Yêu cầu người dùng nhập điểm số và kiểm tra tính hợp lệ (phải là số nguyên >= 0).
    Bẫy lỗi ValueError nếu người dùng nhập sai định dạng (ví dụ: chữ cái).

    Args:
        prompt (str): Câu thông báo yêu cầu nhập liệu.

    Returns:
        int: Số điểm hợp lệ được nhập từ người dùng.
    """
    while True:
        try:
            score_input = input(prompt)
            score = int(score_input)
            if score < 0:
                print("\nĐiểm số phải lớn hơn hoặc bằng 0.")
                logging.error(f"Negative score input detected: {score}")
                continue
            return score
        except ValueError as e:
            print("\nĐiểm số phải là số nguyên. Vui lòng nhập lại.")
            logging.error(f"Invalid score input. Error: {e}")

def update_score(match_list):
    """
    Cập nhật tỷ số cho một trận đấu cụ thể và thay đổi trạng thái thành Completed 
    (với logic bẫy lỗi và xác nhận cho trường hợp hòa 0-0).

    Args:
        match_list (list): Danh sách các trận đấu hiện tại trong hệ thống.

    Returns:
        None
    """
    print("\n--- CẬP NHẬT TỶ SỐ TRẬN ĐẤU ---")
    match_id = input("Nhập mã trận đấu cần cập nhật: ").strip()

    if not match_id:
        print("\nMã trận đấu không được để trống.")
        logging.warning("User tried to update a match with empty match ID.")
        return
    
    target_match = None
    for match in match_list:
        if match.get("match_id") == match_id:
            target_match = match
            break
            
    if not target_match:
        print(f"\nKhông tìm thấy trận đấu mang mã {match_id}.")
        logging.warning(f"User tried to update non-existing match {match_id}")
        return

    print(f"\nTrận đấu: {target_match['team_a']} vs {target_match['team_b']} ({target_match['status']})")
    
    score_a = get_valid_score("Nhập điểm Đội A: ")
    score_b = get_valid_score("Nhập điểm Đội B: ")

    is_completed = True
    if score_a == 0 and score_b == 0:
        confirm = input("\nTỷ số đang là 0-0. Trọng tài có xác nhận trận đã hoàn thành không? (y/n): ").strip().lower()
        if confirm != 'y':
            is_completed = False

    target_match["score_a"] = score_a
    target_match["score_b"] = score_b
    target_match["status"] = "Completed" if is_completed else "Pending"

    print(f"\nThành công: Đã cập nhật tỷ số trận đấu {match_id}.")
    logging.info(f"Match {match_id} score updated successfully")

def determine_winner(match):
    """
    Phân tích tỷ số để xác định đội chiến thắng, kết quả hòa, hoặc trạng thái chưa bắt đầu.

    Args:
        match (dict): Dictionary chứa dữ liệu của một trận đấu.

    Returns:
        str: Tên đội thắng, "Draw" nếu hòa, "Not Started" nếu trạng thái là Pending, 
             hoặc "Data Error" nếu dữ liệu bị lỗi.
    """
    try:
        if match["status"] == "Pending":
            return "Not Started"
            
        score_a = int(match["score_a"])
        score_b = int(match["score_b"])
        
        if score_a > score_b:
            return match["team_a"]
        elif score_b > score_a:
            return match["team_b"]
        else:
            return "Draw"
    except KeyError:
        return "Data Error"

def generate_report(match_list):
    """
    Lọc danh sách các trận đấu đã hoàn thành và in báo cáo thống kê kèm kết quả người thắng cuộc.

    Args:
        match_list (list): Danh sách các trận đấu hiện tại trong hệ thống.

    Returns:
        None
    """
    logging.info("User generated tournament report.")
    print("\n--- BÁO CÁO THỐNG KÊ GIẢI ĐẤU ---")
    
    completed_count = 0
    for match in match_list:
        if match.get("status") == "Completed":
            try:
                winner = determine_winner(match)
                match_id = match["match_id"]
                team_a = match["team_a"]
                team_b = match["team_b"]
                score_a = match["score_a"]
                score_b = match["score_b"]
                
                print(f"{match_id}: {team_a} {score_a}-{score_b} {team_b} | Kết quả: {winner}")
                completed_count += 1
            except KeyError:
                continue

    if completed_count == 0:
        print("Chưa có trận đấu nào hoàn thành.")
        
    print(f"\nTổng số trận đã hoàn thành: {completed_count}")

def main():
    """
    Vòng lặp chính của chương trình quản lý menu và điều hướng các chức năng.
    
    Args:
        Không có.
        
    Returns:
        None
    """
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS =====")
        print("1. Hiển thị lịch thi đấu & Kết quả")
        print("2. Thêm trận đấu mới")
        print("3. Cập nhật tỷ số trận đấu")
        print("4. Báo cáo thống kê")
        print("5. Thoát chương trình")
        print("==================================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == '1':
            display_matches(matches)
        elif choice == '2':
            add_match(matches)
        elif choice == '3':
            update_score(matches)
        elif choice == '4':
            generate_report(matches)
        elif choice == '5':
            print("\nĐang thoát chương trình...")
            logging.info("System closed and exited by user.")
            sys.exit(0)
        else:
            print("\nLựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 5.")
            logging.warning("Invalid menu choice selected.")

main()