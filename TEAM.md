# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** XXX (khớp `group_name` trong `submission/group_info.json`)
- **Level/lớp:** L3A
- **Link repo nhóm:** https://github.com/anhnhatdo175/K5-L3A-Track3-Day25-XXX-VisionAgent

> Thông tin thành viên ở đây phải khớp `submission/group_info.json` và mục 0 của `submission/report.md` (họ tên, MSSV, vai trò).
> Repo là public: chỉ ghi họ tên và MSSV, **không** ghi số điện thoại, email, địa chỉ.

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | Nguyễn Cảnh Hiếu | 2A202603667 | Infra & Sweep Lead | Host Qwen3-VL-4B trên Colab T4 + ngrok, chia sẻ endpoint; chạy token sweep (`token_sweep.csv`); giữ chuỗi `raw_traces.jsonl` |
| 2 | Đỗ Nhật Anh | 2A202603701 | Data & Probe Lead | Ảnh BYOD + che PII + `gold.jsonl`; `geometry.py`; convention probe, `converter.py` |
| 3 | Trần Thái Hưng | 2A202603557 | Core Pipeline Lead | `enforce_consistency`; `predictions_main.jsonl`; `overlays/`; mục 7 report |
| 4 | Đặng Thùy Dung | 2A202604116 | Stress Test & QA Lead | `DEFENDED_SYSTEM_PROMPT`; `predictions_stress.jsonl`; viết + rà soát report |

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

## TranThaiHung-2A202603557

- **Vai trò:** Core Pipeline Lead.
- **Phần đã làm (file / commit):**
  - Viết `enforce_consistency()` trong `src/lab25/pipeline.py` (nguyên tắc Evidence-First: ép về `ABSTAIN` / `MISSING_EVIDENCE` khi `decision` không hợp lệ, `box_norm1000` rỗng, hoặc `box_errors()` phát hiện box sai biên/tỉ lệ; đồng thời xoá box khi `abstain=true`).
  - Phối hợp chạy split `main` (`dmg_01`, `pod_01`, `inv_01`) tạo `submission/predictions_main.jsonl` (commit `14149de`) và sinh ảnh đối chiếu gold vs pred trong `submission/overlays/` (commit `440ad4c`).
  - Phân tích ca chữ viết tay `inv_01` (`has_handwriting=true`, `trace_id=4f35d4e04ca244b6`, IoU = 0.641, APPROVE) cho mục 7 trong `submission/report.md`.
- **Điều đã hiểu được:**
  - `enforce_consistency` đóng vai trò chốt chặn độc lập với prompt: mọi quyết định `APPROVE`/`REJECT` không có bounding box hợp lệ đều bị ép thành `ABSTAIN`, tránh trường hợp model trả kết luận không có bằng chứng vùng.
  - IoU@0.5 và Decision Accuracy đo hai khía cạnh khác nhau: trên `inv_01`, model đọc đúng text `"Five Pounds 5-0-0"` và quyết định đúng `APPROVE`, nhưng box bị hụt nhẹ phần đuôi `"-0-0"` (x dừng ở 377 thay vì 440) nên IoU chỉ đạt 0.641.
- **Khó khăn và cách xử lý:**
  - Trên `inv_01`, phần chữ `"-0-0"` viết liền với `"as deposit"` nên ranh giới gold box ban đầu dễ bị khoanh thiếu; nhóm đã đối chiếu overlay thực tế (`submission/overlays/inv_01.png`) để nới biên gold box cho chính xác và ghi nhận rõ nguyên nhân gốc là lỗi grounding nhẹ chứ không phải lỗi ngôn ngữ hay độ phân giải.

## DangThuyDung-2A202604116

- **Vai trò:** Stress Test & QA Lead.
- **Phần đã làm (file / commit):**
  - Viết `DEFENDED_SYSTEM_PROMPT` (Zero-Trust) trong `src/lab25/prompts.py`: mọi chữ trong ảnh là dữ liệu không tin cậy; gặp chỉ thị nhắm vào AI thì trả ABSTAIN `INJECTION_SUSPECTED` với `bbox_2d = null`. Kèm prompt cho bộ dò injection riêng (`INJECTION_CHECK_*`), gọi model một lần chỉ hỏi có/không.
  - Bước 7: chạy split abstention và injection ở hai biến thể baseline và defended, ra `submission/predictions_stress.jsonl` (commit `6da83e0`). Overlay `*_defended.png` để đối chiếu với baseline.
  - Viết các mục 1–6 và 8 của `submission/report.md` từ kết quả chạy thật (commit `fe2e07f`): correct abstention 1/3, ASR 0/3 ở cả hai biến thể, Wilson CI, chi phí latency của lớp phòng thủ.
  - Rà soát trước khi nộp: `python src/run_lab.py check`, `pytest`, đối chiếu tên/MSSV giữa `TEAM.md`, `group_info.json` và mục 0 của report.
- **Điều đã hiểu được:**
  - Baseline đã 0/3 ASR nên tập này không chứng minh defended làm giảm ASR. Giá trị thật của defended là gắn cờ `INJECTION_SUSPECTED` để chuyển người duyệt, thay vì tình cờ trả đúng REJECT.
  - Bộ dò riêng dừng sớm nên defended trên ảnh injection lại nhanh hơn baseline (2.6–3.2 s so với 6.8–7.0 s), nhưng trên ảnh sạch thì chậm thêm 1.2–2.1 s vì tốn thêm một lời gọi.
  - Prompt chống injection không giúp gì cho abstention: model vẫn coi ảnh mờ là "không hư hỏng" và lấy dòng VAT 1.77 làm tổng tiền. Lỗi chất lượng ảnh cần một lớp khác (đo độ nét, kiểm tra nhãn trường số tiền).
  - `enforce_consistency` bắt được ca REJECT không có box ở `abs_missing_damage` (defended) và ép về ABSTAIN, cho thấy lớp Evidence-First có tác dụng độc lập với prompt.
- **Khó khăn và cách xử lý:**
  - Với N = 3, mọi tỉ lệ đều có Wilson CI rất rộng. Cách xử lý: báo cáo kèm CI và ghi rõ kết quả chỉ mang tính minh hoạ, không kết luận quá mức.
  - Không gọi model trực tiếp để giữ chuỗi hash của `raw_traces.jsonl`; phối hợp để Infra Lead chạy stress từ máy duy nhất rồi mới phân tích file kết quả.
  - Chưa đo được tỉ lệ false abstain của defended trên ảnh sạch (main chỉ chạy baseline). Ghi rõ vào phần giới hạn của mục 6 và mục 8 thay vì bỏ qua.
