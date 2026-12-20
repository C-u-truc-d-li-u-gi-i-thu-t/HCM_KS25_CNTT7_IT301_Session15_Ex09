# Phân tích và thiết kế: bảng xếp hạng shop

## 1. Input / Output

| Phương thức | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `add(code, rating)` | `code: str`, `rating: int/float` | Chuỗi xác nhận thêm; bảng được chèn đúng thứ tự | Chuẩn hóa mã (bỏ khoảng trắng, viết hoa); kiểm tra mã trước, điểm [0,5] sau đó trùng; trả thông báo lỗi tương ứng, bảng không đổi |
| `update(code, rating)` | `code: str`, `rating: int/float` | Chuỗi xác nhận gồm điểm cũ và mới; cập nhật đúng hạng | Kiểm tra điểm trước khi tra mã; điểm ngoài [0,5] trả lỗi; mã không có trả `Không có shop ...`; không làm đổi bảng khi lỗi |
| `top(k)` | `k: int` | Danh sách tối đa k chuỗi xếp hạng đầu bảng | `k <= 0` trả `[]`; k lớn hơn số shop trả toàn bộ |
| `rank_of(code)` | `code: str` | Chuỗi `MÃ đứng thứ hạng/tổng` | Chuẩn hóa mã; không có shop trả `Không có shop MÃ` |

Điểm hợp lệ nằm trong đoạn đóng từ 0 đến 5. Với `add`, mã sai được báo trước điểm sai; trùng được xét sau cả hai kiểm tra. Mã nhập thường hoặc có khoảng trắng được chuẩn hóa trước khi dùng.

## 2. Thiết kế dữ liệu và hàm so sánh

Dùng `entries`, một danh sách các cặp `(mã, điểm)` luôn được xếp sẵn, và `positions`, từ điển ánh xạ mã đến chỉ số hiện tại. Danh sách hỗ trợ duyệt top; từ điển kiểm tra trùng và lấy hạng nhanh. Sau khi dịch danh sách, các vị trí bị ảnh hưởng được cập nhật.

`a` đứng trước `b` khi điểm của `a` lớn hơn điểm của `b`, hoặc điểm bằng nhau và mã của `a` nhỏ hơn theo thứ tự chuỗi.

```text
comes_before(a, b):
    nếu a.rating > b.rating: trả về True
    nếu a.rating == b.rating và a.code < b.code: trả về True
    ngược lại: trả về False
```

Tìm điểm chèn bằng tìm kiếm nhị phân. Sau đó thêm phần tử cuối danh sách và dịch lần lượt phần đuôi sang phải để tạo chỗ trống, không gọi `insert()`.

## 3. Giải thuật update từng bước và lưu đồ

1. Chuẩn hóa mã.
2. Kiểm tra điểm; nếu ngoài [0,5], trả thông báo lỗi ngay.
3. Tra mã trong `positions`; nếu không có, trả thông báo không có shop.
4. Lưu điểm cũ, xóa shop khỏi `entries` và xóa khóa mã khỏi `positions`.
5. Cập nhật chỉ số của các shop bị dịch sau khi xóa.
6. Tìm vị trí mới bằng tìm kiếm nhị phân theo điểm mới.
7. Dịch phần đuôi, đặt shop ở vị trí mới và cập nhật `positions`.
8. Trả thông báo cập nhật.

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Chuẩn hóa mã]
    B --> C{Điểm trong 0..5?}
    C -- Không --> D[Trả lỗi điểm]
    C -- Có --> E{Mã có trong positions?}
    E -- Không --> F[Trả không có shop]
    E -- Có --> G[Lưu điểm cũ; xóa shop khỏi bảng]
    G --> H[Cập nhật chỉ số bị dịch]
    H --> I[Tìm vị trí mới bằng tìm kiếm nhị phân]
    I --> J[Dịch phần đuôi và chèn shop mới]
    J --> K[Cập nhật positions]
    K --> L[Trả thông báo cập nhật]
```

Phải xóa trước khi chèn để cùng một shop chỉ có một bản ghi. Nếu chỉ chèn bản ghi mới, shop sẽ xuất hiện hai lần và số lượng shop tăng sai.

## 4. Chạy tay bảy lệnh add

| Lệnh | Thông báo | Bảng sau lệnh |
|---|---|---|
| `add("SL101", 4.6)` | Đã thêm SL101: 4.6 sao | SL101 4.6 |
| `add("SL102", 4.9)` | Đã thêm SL102: 4.9 sao | SL102 4.9; SL101 4.6 |
| `add(" sl103 ", 4.6)` | Đã thêm SL103: 4.6 sao | SL102 4.9; SL101 4.6; SL103 4.6 |
| `add("SL1A4", 4.0)` | Mã không hợp lệ: SL1A4 | SL102 4.9; SL101 4.6; SL103 4.6 |
| `add("SL104", 5.3)` | Điểm không hợp lệ: 5.3 | SL102 4.9; SL101 4.6; SL103 4.6 |
| `add("SL101", 3.0)` | Shop đã có: SL101 | SL102 4.9; SL101 4.6; SL103 4.6 |
| `add("SL105", 3.8)` | Đã thêm SL105: 3.8 sao | SL102 4.9; SL101 4.6; SL103 4.6; SL105 3.8 |

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| Thêm `" sl101 "` điểm 4.6, sau đó thêm `SL101` điểm 4.0 | Chuẩn hóa thành SL101; lệnh hai báo shop đã có; chỉ một shop | Khớp với test `test_ma_va_diem_khong_hop_le_trung` |
| Thêm `SL109`, `SL101`, `SL105`, cùng 4.6 | Thứ tự SL101, SL105, SL109 | Khớp với test `test_cung_diem_ma_nho_truoc` |
| Thêm `SL104` điểm 5.3 và `SL105` điểm -1 | Cả hai bị từ chối, bảng ban đầu không đổi | Khớp với test `test_ma_va_diem_khong_hop_le_trung` |
| Tạo SL101=4.6, SL102=4.9, SL103=3.0; cập nhật SL103=5.0 | SL103 lên hạng 1, vẫn có đúng 3 shop | Khớp với test `test_cap_nhat_doi_vi_tri` |
| Gọi `top(0)`, `top(-3)` và `rank_of(SL777)` | Hai danh sách rỗng; báo không có SL777 | Khớp với test `test_k_bien` |
| 1.000 shop và 2.000 lần cập nhật | Bảng đúng thứ tự, đủ 1.000 shop, chạy dưới 3 giây | Khớp với test `test_2000_shop_va_2000_cap_nhat` |

## 6. Độ phức tạp

Với n shop, tìm vị trí chèn mất O(log n) phép so sánh, nhưng dịch danh sách và làm mới chỉ số có thể mất O(n). Bộ nhớ phụ của mỗi thao tác dưới đây là O(1) ngoài danh sách kết quả `top`.

| Phương thức | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `add` | O(n): tìm nhị phân O(log n), dịch/cập nhật chỉ số O(n) | O(1) ngoài phần tử mới |
| `update` | O(n): xóa và chèn đều có thể dịch/cập nhật O(n) | O(1) |
| `top(k)` | O(min(k,n)) để tạo danh sách kết quả | O(min(k,n)) cho kết quả |
| `rank_of` | O(1) trung bình nhờ từ điển `positions` | O(1) |

Nếu xếp lại toàn bộ n shop bằng Insertion sort sau mỗi lần cập nhật, trường hợp xấu nhất tốn O(n^2) cho một lần cập nhật. Cách giữ bảng đã xếp dùng O(n) dịch phần tử cho mỗi cập nhật; tìm vị trí chỉ tốn O(log n). Danh sách Python vẫn cần dịch các phần tử phía sau vị trí thay đổi.
