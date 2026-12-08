# Báo cáo Day 22

| Mục | Nội dung (kèm tệp, step hoặc ID làm nguồn) |
|---|---|
| 1 · Môi trường: link fork, commit, GPU (hoặc chỉ CPU), phiên bản Python và TRL | Fork: https://github.com/tiennguyen0606/K5-L3A-Track3-Day22-NguyenHuuTien-2A202603598-PostTrainingRL. CPU Windows, Python 3.14.5. `results/preflight.json` chưa đạt vì đề yêu cầu Python 3.11–3.13, pytest 8.4.2, PyYAML 6.0.3. GPU và TRL: CHƯA ĐO. |
| 2 · Dữ liệu và calibration (240 ID, dự đoán zero-std) | `results/data/manifest.json`: train GRPO 240, train DAPO 240, dev 160, held-out 200 bài. `results/calibration.json`: 240 ID DAPO; zero-std dự đoán 0.0277216 DAPO và 0.422746 GRPO với G=8. |
| 3 · Trace và 4 metric train của mỗi profile; so `frac_reward_zero_std` với dự đoán; giải thích rollout reuse | CHƯA ĐO: chưa train GPU, không có trace hoặc log bốn metric để so. `num_iterations=2` dùng mỗi rollout cho hai lần cập nhật, giảm chi phí sinh nhưng tăng độ lệch policy. |
| 4 · Dev và threshold đã chọn; bảng ba checkpoint (base, GRPO, DAPO); CI; quyết định; một lỗi cụ thể theo ID; giới hạn của CI; giới hạn khi hai model khác nhau nhiều thứ cùng lúc | CHƯA ĐO: chưa có completion thật, nên threshold vẫn `null`, chưa lock protocol hoặc chạy held-out. Chưa có bảng, CI, lỗi theo ID hay quyết định thay base. CI bootstrap chỉ phản ánh biến thiên do chọn bài; thay đồng thời dữ liệu, loss, clip, mask và reward không cho phép quy tác động cho riêng một thành phần. |
| 5 · FPR, score inflation, exploit mới, cách vá (mô tả ở đây, không sửa `rlvr/verifiers.py` sau khi lock protocol), và ví dụ câu trả lời đúng vẫn được chấm đúng | `data/hack_bank.jsonl`: 40 negative trong 60 dòng; FPR yếu 25/40=0.625, C1 0/40=0.0, tính bằng `rlvr/hacking.py`. Inflation held-out: CHƯA ĐO vì thiếu completion DAPO. Exploit mới: `Đáp số: 12 ` có dấu cách cuối; weak nhận 12, C1 từ chối. Vá bằng kiểm toàn dòng cuối theo C1 và loại completion bị cắt. `Đáp số: 12` với answer `12` vẫn đúng. |
| 6 · Bonus (S1–S4) đã làm, hoặc ghi không làm | Không làm. |

Nếu chưa có run GPU, ghi `CHƯA ĐO` ở các mục cần số liệu và nêu lý do. Với mỗi kết quả định lượng, chỉ rõ nguồn, đơn vị và mẫu số.

Điểm công khai `results/score_public.json`: 63/81. Đây là kiểm tra CPU; không dùng dữ liệu mock làm bằng chứng own.
