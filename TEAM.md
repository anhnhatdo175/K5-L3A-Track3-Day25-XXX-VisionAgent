# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** TODO (khớp `group_name` trong `submission/group_info.json`)
- **Level/lớp:** TODO (ghi đúng mã level/lớp do coach công bố, áp dụng cả L3 và L4)
- **Link repo nhóm:** TODO

> Thông tin thành viên ở đây phải khớp `submission/group_info.json` và mục 0 của `submission/report.md` (họ tên, MSSV, vai trò).
> Repo là public: chỉ ghi họ tên và MSSV, **không** ghi số điện thoại, email, địa chỉ.

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | Nguyễn Cảnh Hiếu | 2A202603667 | Infra & Sweep Lead | Host Qwen3-VL-4B trên Colab T4 + ngrok, chia sẻ endpoint; chạy token sweep (`token_sweep.csv`); giữ chuỗi `raw_traces.jsonl` |
| 2 | Đỗ Nhật Anh | 2A202603701 | Data & Probe Lead | Ảnh BYOD + che PII + `gold.jsonl`; `geometry.py`; convention probe, `converter.py` |
| 3 | TODO | TODO | Core Pipeline Lead | `enforce_consistency`; `predictions_main.jsonl`; `overlays/`; mục 7 report |
| 4 | TODO | TODO | Stress Test & QA Lead | `DEFENDED_SYSTEM_PROMPT`; `predictions_stress.jsonl`; viết + rà soát report |

Nhóm 3 người: xoá dòng 4 ở đây, trong `submission/group_info.json` và trong mục 0 của `submission/report.md`. Chia phần Stress Test & QA cho 3 người và ghi rõ trong cột đóng góp.

Data & Probe Lead viết `src/lab25/geometry.py` (kể cả `wilson_ci`) và Bước 3. Core Pipeline Lead viết `enforce_consistency`, chạy main/overlay, và soạn mục 7 (ca chữ viết tay) của report. Stress Test & QA Lead viết `DEFENDED_SYSTEM_PROMPT` và các mục còn lại của report.

# Cá nhân

INDIVIDUAL — mỗi thành viên tự khai đóng góp và điều đã học.

Mỗi thành viên sao chép mục mẫu bên dưới, đổi tiêu đề thành họ tên không dấu và MSSV của mình, rồi **tự** điền.

## NguyenCanhHieu-2A202603667

- **Vai trò:** Infra & Sweep Lead.
- **Phần đã làm (file / commit):**
  - Chạy notebook `src/Colab_Host_Qwen3_VL_4B_T4.ipynb` trên Colab T4. Model Qwen3-VL-4B 4-bit, VRAM khoảng 2.8 GB. Mở endpoint ra ngoài qua ngrok và chia sẻ URL + key trong nhóm chat riêng, không đưa vào repo.
  - Là máy duy nhất gọi model, chạy theo thứ tự ping → probe → sweep → main → stress. Mỗi bước xong là commit trace ngay để giữ chuỗi hash của `raw_traces.jsonl`. Các commit: `284240d` (probe), `0bcd76a` (sweep), `14149de` (main), `6da83e0` (stress).
  - Bước 4, token sweep: `submission/token_sweep.csv` gồm 4 mức 50176 / 100352 / 200704 / 401408. Sweet spot là 50176. Các nhận xét này nằm ở mục 3 của report.
- **Điều đã hiểu được:**
  - Số token ảnh tăng gần tuyến tính theo `max_pixels`, nhưng VRAM gần như không đổi (+95 MB), vì trọng số 4-bit chiếm phần lớn bộ nhớ.
  - IoU đứng yên từ khoảng 200k pixel. Tăng thêm token sau mức đó chỉ tốn latency.
  - Lần gọi đầu tiên chậm bất thường (6.6 s). Muốn đo latency công bằng thì phải chạy một request làm nóng (warm-up) trước.
  - Trace phải được ghi từ một nguồn duy nhất, theo đúng thứ tự, thì mới kiểm chứng được kết quả.
- **Khó khăn và cách xử lý:**
  - Khi cài thư viện, pip báo xung đột (torchtune cần datasets). Đã xác nhận cảnh báo này không ảnh hưởng tới server nên bỏ qua.
  - Colab tự ngắt sau một thời gian không dùng, chạy lại Bước 5 thì báo `No module named 'qwen_vl_utils'`. Cách xử lý: chạy lại từ ô cài thư viện, rồi nạp model, rồi chạy server. Sau đó set lại `VLM_BASE_URL` vì URL ngrok đã đổi.
  - Trên Windows, console báo lỗi `UnicodeEncodeError`. Sửa bằng cách đặt `PYTHONIOENCODING=utf-8`.

## DoNhatAnh-2A202603701

- **Vai trò:** Data & Probe Lead.
- **Phần đã làm (file / commit):**
  - Gom và chuẩn bị 13 ảnh BYOD cho các split probe, sweep, main, abstention và injection; tạo nhãn chuẩn trong `submission/gold.jsonl`. Ảnh được xử lý bằng `prepare_images.py` để thu nhỏ kích thước và xoá EXIF; che số điện thoại trên `inj_invoice`.
  - Viết `src/lab25/geometry.py`: tính IoU và tỉ lệ diện tích box, kiểm tra box/prediction theo schema và tính Wilson confidence interval.
  - Chạy convention probe trên ba ảnh, ghi kết quả vào `submission/convention_probe.json`; xác định model dùng `norm1000/xyxy` (mean IoU 0.7327) và hoàn thiện `submission/converter.py` theo convention đó.
- **Điều đã hiểu được:**
  - Cần chuẩn hoá box về cùng hệ `[xmin, ymin, xmax, ymax]` trong khoảng 0–1000 trước khi so sánh; probe nhiều giả thuyết về scale và thứ tự trục giúp chọn convention bằng IoU thay vì đoán.
  - IoU phụ thuộc vào độ rộng của cả gold box lẫn prediction, nên hai box cùng chỉ đúng vùng nhưng khác ranh giới vẫn có thể cho IoU thấp. Trên `probe_invoice`, model khoanh rộng hơn gold quanh dòng tổng tiền.
  - Wilson CI hữu ích khi báo cáo tỉ lệ trên tập nhỏ; với chỉ ba ảnh mỗi split, khoảng tin cậy vẫn rộng và kết quả cần được xem là minh hoạ.
- **Khó khăn và cách xử lý:**
  - Nguồn ảnh và quyền sử dụng cần được ghi nhận rõ: phần lớn ảnh ngoài probe lấy từ Wikimedia Commons; ghi nguồn, tác giả và giấy phép trong report, đồng thời xử lý ảnh theo yêu cầu của dataset.
  - Ranh giới gold box có phần chủ quan, nhất là với nội dung hoá đơn. Đối chiếu kết quả probe với ảnh và ghi rõ trường hợp `probe_invoice` có IoU thấp để phân biệt khác biệt ranh giới với convention sai.
  - Ảnh hoá đơn có thể chứa thông tin cá nhân; che số điện thoại trên `inj_invoice` trước khi đưa vào bộ dữ liệu.

## TODO_HoVaTen-MSSV (Core Pipeline Lead)

- **Vai trò:** Core Pipeline Lead.
- **Phần đã làm (file / commit):** TODO. Gợi ý: `enforce_consistency` trong `src/lab25/pipeline.py`, `predictions_main.jsonl`, `overlays/`, mục 7 report.
- **Điều đã hiểu được:** TODO
- **Khó khăn và cách xử lý:** TODO

## TODO_HoVaTen-MSSV (Stress Test & QA Lead)

- **Vai trò:** Stress Test & QA Lead.
- **Phần đã làm (file / commit):** TODO. Gợi ý: `DEFENDED_SYSTEM_PROMPT` trong `src/lab25/prompts.py`, `predictions_stress.jsonl`, `report.md`, rà soát trước khi nộp.
- **Điều đã hiểu được:** TODO
- **Khó khăn và cách xử lý:** TODO
