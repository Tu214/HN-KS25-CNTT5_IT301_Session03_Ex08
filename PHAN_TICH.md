# Phân tích và thiết kế: kiểm tra voucher Lazada

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (2 cách xem) | Lựa chọn `1`/`2` (`str`), số voucher `k` (`str`) nếu chọn `2` | `1`: Danh sách `1..n` dạng `<i>. <mã> \| <giá>k` và dòng `Tổng: <n> voucher, giá trị <tổng>k`. `2`: `<mã> \| <giá>k` (tối đa `k` voucher mới nhất trước). | Lô rỗng: `Lô voucher đang trống.`. `k` sai: `Lỗi: Số voucher phải là số nguyên dương`. Menu phụ sai: `Lựa chọn không hợp lệ.` |
| 2 | Mã voucher (`str`), giá trị (`str`) | `Đã phát <mã> trị giá <giá>k. Lô có <m> voucher.` | Mã sai: `Lỗi: Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ`. Giá trị sai: `Lỗi: Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)` |
| 3 (Kiểm tra trùng) | Giải pháp `1`/`2` (`str`) | `Mã trùng: <mã> (<k> lần), ...` (tăng dần theo mã). | Không trùng, lô rỗng hoặc chỉ có một mã: `Không có mã trùng.`. Menu phụ sai: `Lựa chọn không hợp lệ.` |
| 4 | Không nhập thêm | Bảng `n \| giải pháp 1 (ms) \| giải pháp 2 (ms)` cho `1000, 2000, 4000`; hiển thị thêm tỉ lệ tăng khi `n` gấp đôi. | Không có. |
| 5 | Không nhập thêm | `Đã khóa lô voucher. Tạm biệt!` và kết thúc chương trình. | Không có. |
| Menu chính | Lựa chọn `1-5` (`str`) | Thực hiện chức năng tương ứng. | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |
| Menu phụ | Lựa chọn `1-2` (`str`) | Thực hiện chức năng xem voucher hoặc chọn giải pháp tìm mã trùng. | `Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình

1. Khởi tạo danh sách `vouchers = make_vouchers()`.
2. Hiển thị menu chính và nhận lựa chọn từ `1` đến `5`.
3. Nếu chọn `1`:
   - Hiển thị menu phụ gồm 2 cách xem voucher.
   - Chọn `1`: Nếu lô rỗng, in `Lô voucher đang trống.`. Nếu có dữ liệu, in toàn bộ voucher theo thứ tự từ đầu đến cuối, đánh số từ `1` đến `n`, sau đó tính và in tổng số voucher cùng tổng giá trị.
   - Chọn `2`: Nhập số lượng `k`, kiểm tra `k` là số nguyên dương. Nếu hợp lệ, lấy tối đa `k` voucher cuối danh sách và đảo ngược để voucher mới nhất hiển thị trước.
   - Nếu lựa chọn menu phụ không hợp lệ, in `Lựa chọn không hợp lệ.`.
4. Nếu chọn `2`:
   - Nhập mã voucher, chuẩn hóa bằng `strip().upper()`.
   - Kiểm tra mã có đúng 8 ký tự chữ hoặc số và bắt đầu bằng `LZ`.
   - Nhập giá trị voucher, kiểm tra thuộc một trong các giá trị `10`, `20`, `50`, `100`.
   - Nếu dữ liệu hợp lệ, thêm voucher vào cuối danh sách `vouchers` và in thông báo phát hành thành công.
   - Nếu dữ liệu không hợp lệ, in thông báo lỗi tương ứng và không thay đổi danh sách.
5. Nếu chọn `3`:
   - Hiển thị menu phụ để chọn giải pháp `1` hoặc `2`.
   - Chọn `1`: Gọi hàm `find_duplicates_v1(vouchers)`.
   - Chọn `2`: Gọi hàm `find_duplicates_v2(vouchers)`.
   - In danh sách các mã voucher bị trùng theo thứ tự tăng dần của mã.
   - Nếu không có mã trùng, lô rỗng hoặc chỉ có một mã, in `Không có mã trùng.`.
   - Việc kiểm tra mã trùng không làm thay đổi danh sách `vouchers`.
6. Nếu chọn `4`:
   - Gọi hàm `benchmark((1000, 2000, 4000))`.
   - Đo thời gian thực thi của hai giải pháp với các kích thước dữ liệu `1000`, `2000`, `4000`.
   - In bảng kết quả thời gian theo đơn vị mili giây (ms).
   - Tính tỉ lệ tăng thời gian khi số lượng voucher tăng gấp đôi.
7. Nếu chọn `5`:
   - In `Đã khóa lô voucher. Tạm biệt!`.
   - Kết thúc chương trình.
8. Nếu lựa chọn menu chính không hợp lệ, in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và tiếp tục hiển thị menu.

## 3. Hai giải pháp tìm mã trùng

### Giải pháp 1

- Ý tưởng: Thu thập danh sách các mã duy nhất theo thứ tự xuất hiện, sau đó với từng mã duy nhất gọi `.count(code)` trên toàn bộ danh sách mã để lấy số lần xuất hiện, lọc các mã có tần suất `>= 2` rồi sắp xếp tăng dần theo mã.

- Minh họa trên lô mẫu (7 voucher):

  Mã duy nhất:

  ```python
  ["LZ8K2Q1A", "LZ3M9P0B", "LZ7T4R2C", "LZ1X5W6D"]
  ```

  Kết quả đếm:

  - `LZ8K2Q1A` -> `3`
  - `LZ3M9P0B` -> `2`
  - `LZ7T4R2C` -> `1`
  - `LZ1X5W6D` -> `1`

  Lọc các mã có tần suất `>= 2` và sắp xếp tăng dần theo mã:

  ```python
  [("LZ3M9P0B", 2), ("LZ8K2Q1A", 3)]
  ```

- Mã giả:

  ```text
  unique_codes = []

  for v in vouchers:
      if v[0] not in unique_codes:
          unique_codes.append(v[0])

  all_codes = [v[0] for v in vouchers]

  res = [
      (c, all_codes.count(c))
      for c in unique_codes
      if all_codes.count(c) >= 2
  ]

  sort res by code ascending
  return res
  ```

- Độ phức tạp:
  - Tạo danh sách mã duy nhất: `O(n * u)`.
  - Tạo danh sách `all_codes`: `O(n)`.
  - Đếm số lần xuất hiện bằng `.count()`: `O(n * u)`.
  - Sắp xếp kết quả: `O(u log u)`.
  - Tổng độ phức tạp: `O(n * u)`, trường hợp xấu nhất là `O(n²)`.
  - Bộ nhớ phụ: `O(n)`.

### Giải pháp 2

- Ý tưởng: Duyệt qua danh sách `vouchers` đúng một lượt để đếm số lần xuất hiện của từng mã bằng `dict` (bảng băm), sau đó lấy các cặp `(mã, số_lần)` có số_lần `>= 2` và sắp xếp tăng dần theo mã.

- Minh họa trên lô mẫu (7 voucher):

  Bảng đếm sau 1 lượt:

  ```python
  {
      "LZ8K2Q1A": 3,
      "LZ3M9P0B": 2,
      "LZ7T4R2C": 1,
      "LZ1X5W6D": 1
  }
  ```

  Lọc `>= 2` và sắp xếp theo mã:

  ```python
  [("LZ3M9P0B", 2), ("LZ8K2Q1A", 3)]
  ```

- Mã giả:

  ```text
  freq = {}

  for v in vouchers:
      freq[v[0]] = freq.get(v[0], 0) + 1

  res = [
      (c, cnt)
      for c, cnt in freq.items()
      if cnt >= 2
  ]

  sort res by c ascending
  return res
  ```

- Độ phức tạp:
  - Duyệt danh sách và đếm bằng dictionary: `O(n)` trung bình.
  - Lọc các mã trùng: `O(u)`.
  - Sắp xếp các mã trùng: `O(d log d)`.
  - Tổng độ phức tạp: `O(n + d log d)`, với `d` là số mã trùng và `d <= u <= n`.
  - Bộ nhớ phụ: `O(u)`.

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | `O(n * u)`, trường hợp xấu nhất `O(n²)`. Khi số mã duy nhất lớn, thời gian tăng nhanh; khi `n` gấp đôi có thể tăng khoảng 4 lần. | `O(n + d log d)` trung bình. Duyệt một lượt bằng `dict`, khi `n` gấp đôi thời gian thường tăng gần 2 lần. |
| Bộ nhớ phụ | `O(n)`, lưu danh sách mã duy nhất, danh sách mã và kết quả. | `O(u)`, lưu bảng đếm `freq` và danh sách kết quả. |
| Độ dễ đọc | Rõ ràng, trực quan, dễ hiểu với người mới học Python. | Gọn, sử dụng dictionary để đếm tần suất, đúng chuẩn Python. |
| Dễ bảo trì | Dễ hiểu nhưng kém linh hoạt khi dữ liệu tăng lớn. | Dễ mở rộng, dễ tối ưu và phù hợp với dữ liệu lớn. |
| Phù hợp lô 200.000 mã | Không phù hợp khi có nhiều mã duy nhất vì số phép kiểm tra và đếm tăng rất nhanh. | Rất phù hợp vì chỉ cần một lượt duyệt để đếm, sau đó lọc và sắp xếp kết quả. |

Phiên bản Python, máy đo: (điền phiên bản Python, CPU, RAM và cấu hình máy thực tế khi đo).

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 1.000 | (điền số đo) | (điền số đo) |
| 2.000 | (điền số đo) | (điền số đo) |
| 4.000 | (điền số đo) | (điền số đo) |

Lựa chọn và lý do:

Chọn Giải pháp 2 cho lô dữ liệu 200.000 mã vì chỉ cần duyệt qua danh sách một lượt để đếm số lần xuất hiện bằng `dict`, có độ phức tạp trung bình `O(n)`, sau đó lọc và sắp xếp các mã trùng. Trong khi đó, Giải pháp 1 phải sử dụng `.count()` nhiều lần trên toàn bộ danh sách, khiến độ phức tạp có thể lên đến `O(n²)`.

Giải pháp 2 có tốc độ xử lý nhanh hơn, tiết kiệm thời gian và phù hợp với dữ liệu lớn. Vì vậy, đây là lựa chọn phù hợp để kiểm tra mã voucher trùng trong lô 200.000 mã, đặc biệt khi cần xử lý nhanh trước giờ mở bán.