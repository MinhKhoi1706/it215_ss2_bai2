'''
1. Endpoint hiện tại trong source code: /student
2. Lỗi 404 do hệ thống chưa định nghĩa đường dẫn /students, chỉ nhận diện đúng /student.
3. Tên /student ở dạng số ít, không phản ánh đúng nghiệp vụ lấy "danh sách" (số nhiều).
4. Dòng return students[0] chỉ lấy phần tử đầu tiên (chỉ số 0), làm mất toàn bộ các sinh viên phía sau.
5. Đường dẫn đúng theo yêu cầu: /students
'''

from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]


@app.get("/students")
def get_all_students():
    return students