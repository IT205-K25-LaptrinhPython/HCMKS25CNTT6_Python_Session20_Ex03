import unittest
from main import determine_winner

class TestDetermineWinner(unittest.TestCase):
    """
    Lớp Unit Test dùng để kiểm tra logic của hàm determine_winner.
    """
    
    def test_team_a_wins(self):
        """
        Test Case 1: Kiểm tra logic trả về tên Đội A khi điểm score_a lớn hơn score_b.
        
        Returns: None
        """
        match_data = {
            "match_id": "M01",
            "team_a": "T1",
            "team_b": "GenG",
            "score_a": 2,
            "score_b": 0,
            "status": "Completed"
        }
        result = determine_winner(match_data)
        self.assertEqual(result, "T1")
        
    def test_draw(self):
        """
        Test Case 2: Kiểm tra logic trả về 'Draw' khi điểm 2 đội bằng nhau và trạng thái đã hoàn thành.
        
        Returns: None
        """
        match_data = {
            "match_id": "M02",
            "team_a": "JDG",
            "team_b": "BLG",
            "score_a": 1,
            "score_b": 1,
            "status": "Completed"
        }
        result = determine_winner(match_data)
        self.assertEqual(result, "Draw")
        
    def test_not_started(self):
        """
        Test Case 3: Kiểm tra logic trả về 'Not Started' khi trận đấu có trạng thái là 'Pending'.
        
        Returns: None
        """
        match_data = {
            "match_id": "M03",
            "team_a": "G2",
            "team_b": "FNC",
            "score_a": 0,
            "score_b": 0,
            "status": "Pending"
        }
        result = determine_winner(match_data)
        self.assertEqual(result, "Not Started")

if __name__ == "__main__":
    unittest.main()