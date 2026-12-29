# Phân tích và thiết kế: tốc độ bốc dỡ Gemadept

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem hàng chờ | Không nhập | `Mã | số container container` từng tàu | Không có tàu thì `Chưa có tàu nào` |
| 2. Thêm tàu | Mã tàu, số container | `Đã thêm <mã>` | Sai mã, trùng mã, số container ngoài 1-5000 |
| 3. Chọn giải pháp | 1 hoặc 2 | Giải pháp 1 in `Đang dùng giải pháp 1`; giải pháp 2 chọn ngầm | Sai khác 1/2 |
| 4. Tìm tốc độ | Số giờ từ 1 đến 10000 | Giờ từng tàu; dòng tốc độ tối thiểu; dòng giải pháp và số lần kiểm tra | Không có tàu; số giờ không hợp lệ; giờ ít hơn số tàu |
| 5. Đo | Không nhập | Bảng thời gian và số lần kiểm tra | Không có |
| 6. Thoát | Không nhập | `Tạm biệt!` | Không có |

## 2. Luồng chương trình

1. Tạo hàng chờ mẫu và đặt giải pháp mặc định là 2.
2. Vòng lặp đọc lựa chọn 1-6.
3. Trước tìm tốc độ, kiểm tra số giờ và khả thi.
4. Gọi hàm giải pháp đang chọn, tính số giờ từng tàu tại tốc độ tối thiểu.
5. Lỗi dữ liệu hoặc lỗi nghiệp vụ chỉ in dòng `Lỗi:` rồi quay lại menu.
6. Chọn 6 kết thúc.

## 3. Hai giải pháp: ý tưởng, tính đơn điệu, mã giả

Giải pháp 1 thử `speed=1,2,...` đến khi `hours_needed(ships,speed)<=hours`. Giải pháp 2 tìm nhị phân trên đoạn `[1, max(container)]` để tìm tốc độ kịp nhỏ nhất.

Hàm `hours_needed` đơn điệu không tăng: tăng tốc độ làm số giờ mỗi tàu không tăng. Đoạn tìm bắt đầu 1 và kết thúc tàu có container lớn nhất vì tốc độ bằng số container lớn nhất làm mỗi tàu cần đúng 1 giờ trở xuống, nên chắc chắn kịp khi `hours >= len(ships)`.

Mã giả nhị phân:

```text
lo = 1; hi = max_container; best = hi
while lo <= hi:
    mid = (lo + hi) / 2
    if hours_needed(ships, mid) <= hours:
        best = mid
        hi = mid - 1
    else:
        lo = mid + 1
return best
```

Số giờ trên dữ liệu mẫu: tốc độ 45 → 60 giờ, 90 → 20 giờ, 100 → 18 giờ, 610 → 5 giờ. Tính đơn điệu giảm.

## 4. Giải pháp 2: bất biến, chạy tay 20 giờ

Bất biến: `best` là một tốc độ kịp nhỏ nhất đã biết trong các lần kiểm tra; mọi đáp án nhỏ hơn `lo` đã được loại, mọi đáp án lớn hơn `hi` không cần xét sau.

Với 20 giờ, dữ liệu mẫu và nhị phân đoạn `[1,610]`:
- mid 305: tổng 7 giờ kịp → best=305, hi=304
- mid 152: tổng 13 giờ kịp → best=152, hi=151
- mid 76: tổng 23 giờ không kịp → lo=77
- mid 114: tổng 16 giờ kịp → best=114, hi=113
- mid 95: tổng 20 giờ kịp → best=95, hi=94
- mid 85: tổng 23 giờ không kịp → lo=86
- mid 90: tổng 20 giờ kịp → best=90, hi=89
- Tiếp tục loại khoảng còn lại rồi trả 90. Tổng thực tế `4+2+7+1+6=20`.

## 5. So sánh 5 tiêu chí và số đo

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ | Chậm, thử từng tốc độ tới đáp án | Rất nhanh, logarit |
| Bộ nhớ | O(1) ngoài dữ liệu đầu vào | O(1) ngoài dữ liệu đầu vào |
| Độ dễ đọc | Trực tiếp, dễ hiểu | Cần hiểu tính đơn điệu |
| Dễ bảo trì | Logic đơn giản | Cần giữ bất biến lo/hi/best |
| Phù hợp bối cảnh | Hàng chờ nhỏ | Hàng chờ lớn, truy vấn định kỳ |

Phiên bản Python, máy đo:

Python 3.13.14, Windows, 64-bit.

| n | giải pháp 1 (ms) | giải pháp 2 (ms) | kiểm tra 1 | kiểm tra 2 |
|---:|---:|---:|---:|---:|
| 100 | 6.7 | 0.1 | 894 | 13 |
| 200 | 15.0 | 0.2 | 934 | 12 |
| 400 | 37.0 | 0.4 | 962 | 12 |

Giải pháp 1: O(C·n), `C` là tốc độ tối thiểu. Giải pháp 2: O(n·log M), `M=max(container)`.

## 6. Lựa chọn

Chọn giải pháp 2 làm mặc định vì số lần kiểm tra luôn khoảng 12-13 với tốc độ tăng theo logarit, nhanh hơn rõ rệt và vẫn giữ cùng kết quả. Giữ giải pháp 1 để đối chiếu/cài đơn giản cho bộ dữ liệu nhỏ.
