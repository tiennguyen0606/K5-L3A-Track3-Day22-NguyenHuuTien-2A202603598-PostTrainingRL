# Phản tư Day 22

1. Với p̂=0.95 và G=8, xác suất zero-std là 0.95⁸+0.05⁸ ≈ 0.66342. Khi beta=0, advantage của nhóm đồng điểm bằng 0 nên gradient reward bằng 0. Trong `results/own/manifest.json`, trung bình `frac_reward_zero_std` ở 5 log cuối là 1.0000 (GRPO) và 0.9167 (DAPO), cao hơn dự đoán calibration ban đầu 0.4227 và 0.0277 vì policy đã học và nhiều nhóm cùng đúng.

2. Trên 200 bài held-out, mỗi checkpoint có 1.000 completion gồm 4 mẫu và 1 greedy mỗi bài (`results/own/heldout.jsonl`). P(đúng | đạt C1) là base 538/996=0.5402, GRPO 967/1000=0.9670, DAPO 979/999=0.9800. Format rate đã cao ở base (0.996), nên phần tăng chủ yếu do tính đúng hơn.

3. pass@1 đo một mẫu; pass@4 đo cơ hội có ít nhất một mẫu đúng trong bốn mẫu. Phân bố đa dạng hơn có thể thắng ở pass@4 dù pass@1 thấp hơn. Trong `results/metrics.json`, DAPO và GRPO cùng pass@4=0.9950, nhưng pass@1 lần lượt 0.9763 và 0.9675. Cả hai có entropy log cuối thấp, 0.0481 và 0.0426 theo `results/own/manifest.json`.

4. `results/metrics.json`: Δpass@1 DAPO−GRPO=0.00875, CI 95% [−0.005, 0.02375], **chứa 0**; chưa đủ bằng chứng DAPO hơn GRPO. Nếu 200 bài Bernoulli độc lập với p≈0.5, SE một tỷ lệ là √(0.25/200)≈0.0354. Để SE khoảng 0.03 cần 278 bài; để biên CI 95% khoảng 0.03 cần khoảng 1.068 bài. SE chênh lệch ghép cặp phụ thuộc tương quan theo bài.

5. Khi dữ liệu, loss, clip, mask và reward cùng đổi, chỉ có thể so hai cấu hình tổng thể. Đối chứng tiếp theo là ablation từng thành phần trên cùng dev, revision, prompt và decoding.

6. FPR của verifier và score inflation theo họ báo động reward hacking. Reward train có thể tăng do model học cách làm verifier yếu nhận nhầm; cần chấm completion thô bằng C1.

7. RLVR phù hợp khi kiểm chứng đáp án tự động được, như số nguyên tồn kho. SFT phù hợp khi có lời giải mẫu tốt. DPO phù hợp khi có cặp câu trả lời được ưa thích hơn nhưng khó viết verifier chính xác.

Khai báo AI: Dùng OpenAI Codex để đọc repo, viết code CPU, chạy và giải thích test. Kiểm lại bằng test công khai, `run.py check CP1`–`CP4` và `evaluate.py`; chưa kiểm GPU hoặc test ẩn.
