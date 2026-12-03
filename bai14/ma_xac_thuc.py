
"""Sinh mã xác thực theo bộ đếm cho thiết bị thanh toán MoMo tại cửa hàng (mô hình đơn giản hóa)."""



def otp_value_v1(seed, counter, mod):
    """Giá trị seed mũ counter rồi lấy phần dư khi chia cho mod (counter >= 0, mod >= 1)."""
    result = 1
    seed = seed % mod

    for _ in range(counter):
        result = (result * seed) % mod

    return result % mod



def otp_value_v2(seed, counter, mod):
    """Cùng kết quả với otp_value_v1, cài theo giải pháp thứ hai."""
    result = 1
    base = seed % mod
    exponent = counter

    while exponent > 0:
        if exponent % 2 == 1:
            result = (result * base) % mod

        base = (base * base) % mod
        exponent //= 2

    return result % mod


def otp_message(seed, counter, mod):
    """Mã hiển thị 6 chữ số trên thiết bị, dùng giải pháp đã chọn."""
    if not isinstance(counter, int) or isinstance(counter, bool) or counter < 0:
        return "Bộ đếm không hợp lệ."

    if not isinstance(seed, int) or isinstance(seed, bool):
        return "Cấu hình thiết bị không hợp lệ."

    if not isinstance(mod, int) or isinstance(mod, bool) or mod < 1 or mod > 1000000:
        return "Cấu hình thiết bị không hợp lệ."

    value = otp_value_v2(seed, counter, mod)

    return f"Mã xác thực lần {counter}: {value:06d}"


if __name__ == "__main__":
    print(otp_message(7, 3, 1000000))
    print(otp_message(123457, 10, 999983))
    print(otp_message(123457, 0, 999983))
    print(otp_message(5, 4, 1))
    print(otp_message(123457, -1, 999983))
    print(otp_message(123457, 5000, 999983))
    print(otp_message(123457, 1000000000, 999983))
