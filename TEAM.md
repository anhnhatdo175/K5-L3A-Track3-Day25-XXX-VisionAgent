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
| 2 | TODO | TODO | Data & Probe Lead | Ảnh BYOD + che PII + `gold.jsonl`; `geometry.py`; convention probe, `converter.py` |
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

## TODO_HoVaTen-MSSV (Data & Probe Lead)

- **Vai trò:** Data & Probe Lead.
- **Phần đã làm (file / commit):** TODO. Gợi ý: `submission/images/`, `gold.jsonl`, `src/lab25/geometry.py`, `convention_probe.json`, `converter.py`.
- **Điều đã hiểu được:** TODO
- **Khó khăn và cách xử lý:** TODO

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
