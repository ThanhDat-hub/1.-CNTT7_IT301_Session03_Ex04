
from tiet_kiem import months_to_goal

assert months_to_goal(5000000, 5000000, 800000) == 0

assert months_to_goal(1000000, 5000000, 800000) == 5

assert months_to_goal(6000000, 5000000, 800000) == 0

assert months_to_goal(1000000, 5000000, 0) is None

assert months_to_goal(0, 100000000, 50000) == 2000

print("Đã vượt qua cả 5 bài kiểm tra!")
