# Phân tích và thiết kế: mã xác thực theo bộ đếm

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `otp_value_v1(seed, counter, mod)` | `seed`: int; `counter`: int không âm; `mod`: int dương | Số nguyên `seed^counter % mod` | `counter=0`: trả về `1 % mod`; `mod=1`: trả về 0; `seed > mod`: vẫn tính đúng nhờ lấy `seed % mod` trước khi tính. |
| `otp_value_v2(seed, counter, mod)` | `seed`: int; `counter`: int không âm; `mod`: int dương | Số nguyên `seed^counter % mod` | Giống v1: `counter=0` trả về `1 % mod`; `mod=1` trả về 0; `seed > mod` vẫn tính đúng. |
| `otp_message(seed, counter, mod)` | `seed`: int; `counter`: int; `mod`: int | Chuỗi thông báo chứa mã xác thực đủ 6 chữ số | `counter` âm hoặc sai kiểu: `Bộ đếm không hợp lệ.`; `mod` ngoài [1, 1.000.000] hoặc `seed` sai kiểu: `Cấu hình thiết bị không hợp lệ.` |

Lưu ý:
- Python coi bool là lớp con của int nên cần loại trừ True và False khi kiểm tra kiểu dữ liệu.
- Nếu cả counter và mod cùng sai, hàm ưu tiên thông báo lỗi bộ đếm.

## 2. Giải pháp 1 – Nhân tuần tự

### Ý tưởng

Khởi tạo biến result bằng 1, sau đó nhân result với seed đúng counter lần. Sau mỗi phép nhân lấy phần dư cho mod để giữ số trung gian nhỏ.

Đây là giải pháp sử dụng vòng lặp, không dùng đệ quy.

### Minh họa trên ví dụ

Với:
- seed = 7
- counter = 3
- mod = 1.000.000

Thực hiện:

- Ban đầu: result = 1.
- Vòng 1: (1 × 7) % 1.000.000 = 7.
- Vòng 2: (7 × 7) % 1.000.000 = 49.
- Vòng 3: (49 × 7) % 1.000.000 = 343.

Kết quả: 343.

Mã xác thực: `000343`.

### Mã giả

```text
result = 1 % mod
base = seed % mod

Lặp counter lần:
    result = (result * base) % mod

Trả về result