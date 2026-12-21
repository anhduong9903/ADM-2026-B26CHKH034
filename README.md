# ADM-2026-B26CHKH034

## Lab 01 — Spark local và khảo sát dữ liệu Bike Sharing

Môn Khai phá dữ liệu nâng cao – PTIT. Bài thực hành ngày 17–18/12/2026. 

### Môi trường đã kiểm tra
- Windows 11 Home Single Language 64-bit (10.0.22631), Intel Core i5-11300H (4 lõi, 8 luồng), RAM hệ thống nhận 7,74 GB.
- Python 3.11.9, OpenJDK Temurin 17, PySpark 3.5.10; mặc định local[2], driver memory 2g, 4 shuffle partitions.
- Không sử dụng cloud để chạy Spark.

### Tái lập trên Windows (PowerShell)

Cài Python 3.11 và JDK 17; đặt JAVA_HOME trỏ tới JDK 17. Thực hiện tại thư mục gốc repository. Nếu chỉ xem minh chứng, không cần chạy lại.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
java -version
.\.venv\Scripts\python.exe scripts\generate_data.py
.\.venv\Scripts\python.exe scripts\lab1_smoke.py
.\.venv\Scripts\python.exe scripts\lab1_explore.py
.\.venv\Scripts\python.exe scripts\lab1_e1.py 1
.\.venv\Scripts\python.exe scripts\lab1_e1.py 2
.\.venv\Scripts\python.exe scripts\lab1_e2.py
```

Các chương trình ghi kết quả mới tại reports/; bản sao kết quả thực tế đã lưu riêng tại reports/lab1/ để giữ nguyên minh chứng. Chạy scripts/lab1_smoke_10groups.py để kiểm thử cá nhân (tệp kết quả lab1_environment.json trong reports/ sẽ bị ghi lại); chạy lại lab1_smoke.py để khôi phục kết quả mặc định.

### Kết quả thực hành
- Smoke Test: 10.000 dòng, 2 partition; mặc định 5 nhóm × 2.000 dòng. Thay modulo 10: 10 nhóm × 1.000 dòng.
- Bike Sharing Synthetic: 17.544 dòng × 17 cột. Biến mục tiêu cnt; không dùng casual hoặc registered làm đặc trưng vì cnt = casual + registered.
- E1 (3 lần đo sau khởi động, cùng workload 1.000.000 dòng): trung vị local[1] 0,209370 s; local[2] 0,367471 s. Kết quả phụ thuộc máy và workload, không suy rộng local[1] nhanh hơn mọi trường hợp.
- E2: lọc ngày làm việc, thống kê 24 khung giờ; trung bình tại 08h = 256,828516, 17h = 258,393064; kiểm chứng Python độc lập cả hai True. Dữ liệu mô phỏng không phải quan sát thực tế.

### Nguồn dữ liệu và quyền sử dụng
Xem data/PROVENANCE.md. Sử dụng dữ liệu Synthetic từ ADM_Local_Spark_Starter (seed 2026). Dữ liệu CSV gốc không đưa lên kho vì giấy phép riêng chưa được nêu rõ; tạo lại hoàn toàn offline bằng scripts/generate_data.py. Dữ liệu thật UCI chỉ là tài liệu tham chiếu schema, không phải dữ liệu thực nghiệm. Không gán giấy phép UCI cho dữ liệu Synthetic.

### Nguồn mã và đóng góp
- common.py, lab1_smoke_original.py, lab1_smoke.py (đã khôi phục) và generate_data.py: từ Starter của học phần.
- lab1_smoke_10groups.py: học viên điều chỉnh modulo và kiểm tra số nhóm.
- lab1_explore.py: tạo theo yêu cầu khảo sát.
- lab1_e1.py, lab1_e2.py: thực hiện với hỗ trợ của ChatGPT; học viên trực tiếp chạy, đối chiếu và lưu kết quả thực tế.
- reports/lab1/: kết quả JSON/CSV, ảnh và biểu đồ minh chứng. Báo cáo PDF sẽ được bổ sung khi có URL, tag và mã commit xác thực.
- Cảnh báo native Hadoop và winutils trên Windows không ngăn các lần chạy đã ghi nhận. Không tải winutils từ nguồn không đáng tin. Cảnh báo SSL khi cài pip phải xử lý chứng chỉ, không tắt xác thực.
