"""
(1) Phân tích lỗi

1. Biến total_points được khai báo ở ngoài hàm nên đây là biến toàn cục (Global Variable). Biến này có thể được truy cập từ nhiều nơi trong chương trình.

2. Lỗi UnboundLocalError xảy ra vì Python thấy câu lệnh:
   total_points = total_points + points_earned
   nên tự động coi total_points bên trong hàm là biến cục bộ (local). Tuy nhiên biến này chưa được gán giá trị trước khi sử dụng nên phát sinh lỗi.

3. Nếu chỉ đọc dữ liệu, ví dụ:
   print(total_points)
   thì chương trình không bị lỗi vì Python có thể truy cập biến toàn cục để lấy giá trị.

4. Cách sửa 1:
   Sử dụng từ khóa global.

global total_points

Dòng này giúp Python hiểu rằng đang sử dụng biến toàn cục thay vì tạo biến cục bộ mới.

5. Cách sửa 2:
   Hàm nên nhận tổng điểm cũ và điểm mới làm tham số, sau đó dùng lệnh:

return total_points + points_earned

để trả về kết quả sau khi cộng điểm.

"""



def add_reward_points(total_points, points_earned):
    print("Đã cộng thêm", points_earned, "điểm.")
return total_points + points_earned

total_points = 100

total_points = add_reward_points(total_points, 50)

print("Tổng điểm hiện tại của khách hàng:", total_points)


