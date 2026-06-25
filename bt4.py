from fastapi import FastAPI

app = FastAPI()

books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20}
]

# (1) Phân tích

# Input: Danh sách books.
# Output: Danh sách sách sắp hết hàng.
# Điều kiện: quantity <= 5.
# Giải pháp 1: Dùng vòng lặp for.
# Giải pháp 2: Dùng List Comprehension.
# Chọn vòng lặp for vì dễ hiểu và dễ xử lý dữ liệu lỗi.
# Các bước: Duyệt danh sách -> Bỏ qua dữ liệu lỗi -> Lấy sách có quantity <= 5 -> Trả kết quả.

# (2) Triển khai

@app.get("/books/low-stock")
def get_low_stock_books():
    low_stock = []

    for book in books:

        if "quantity" not in book:
            continue

        if book["quantity"] < 0:
            continue

        if book["quantity"] <= 5:
            low_stock.append(book)

    if len(low_stock) == 0:
        return {
            "message": "Không có sách nào sắp hết hàng",
            "data": []
        }

    return {
        "message": "Danh sách sách sắp hết hàng",
        "data": low_stock
    }