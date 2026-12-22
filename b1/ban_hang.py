"""Bán hàng và thống kê món trong ca của quầy Phúc Long."""


def make_menu():
    """Có sẵn. Mã món -> (tên món, giá đồng)."""
    return {
        "TS01": ("Trà sữa Phúc Long", 55000),
        "TD02": ("Trà đào", 50000),
        "CF03": ("Cà phê sữa", 45000),
        "TV04": ("Trà vải", 50000),
        "MT05": ("Matcha đá xay", 65000)
    }


def money(amount):
    """Có sẵn. Số tiền có dấu chấm ngăn cách hàng nghìn."""
    return f"{amount:,}".replace(",", ".")


def sell(menu, sales, code_text, qty_text):
    """Ghi một lần bán; trả tên món và tổng số ly trong ca."""

    # Chuẩn hóa mã món.
    code = code_text.strip().upper()

    # Kiểm tra mã món.
    if code not in menu:
        raise ValueError(f"Không có món {code}")

    # Kiểm tra số ly.
    try:
        qty = int(qty_text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Số ly phải từ 1 đến 20")

    if qty < 1 or qty > 20:
        raise ValueError("Số ly phải từ 1 đến 20")

    # Cập nhật số lượng bán.
    name, price = menu[code]

    if code not in sales:
        sales[code] = 0

    sales[code] += qty

    return name, sales[code]


def shift_report(menu, sales):
    """Trả về thống kê từng món và tổng doanh thu."""

    lines = []
    total = 0

    # Duyệt thực đơn để giữ đúng thứ tự món.
    for code in menu:
        if code in sales:
            name, price = menu[code]
            qty = sales[code]
            revenue = qty * price

            lines.append(
                f"{name}: {qty} ly, {money(revenue)}đ"
            )

            total += revenue

    lines.append(f"Tổng doanh thu: {money(total)}đ")

    return lines


def best_sellers(menu, sales):
    """Trả về tên các món bán chạy nhất và số ly."""

    if not sales:
        raise ValueError("Ca này chưa bán món nào")

    # Tìm số ly lớn nhất.
    max_qty = max(sales.values())

    names = []

    # Lấy tất cả món có số ly bằng lớn nhất.
    for code in menu:
        if code in sales and sales[code] == max_qty:
            names.append(menu[code][0])

    return names, max_qty