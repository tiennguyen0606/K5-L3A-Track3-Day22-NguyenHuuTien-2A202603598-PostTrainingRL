# Phản tư Day 22

1. Với p̂=0.95 và G=8, xác suất zero-std là 0.95⁸+0.05⁸ ≈ 0.66342. Khi beta=0, advantage của nhóm đồng điểm bằng 0 nên gradient reward bằng 0. So với log GPU: CHƯA ĐO.

2. CHƯA ĐO: thiếu completion thật để tính P(đúng | đạt C1), nên chưa tách được phần tăng do format và tính đúng.

3. pass@1 đo một mẫu; pass@4 đo cơ hội có ít nhất một mẫu đúng trong bốn mẫu. Phân bố đa dạng hơn có thể thắng ở pass@4 dù pass@1 thấp hơn. Bảng checkpoint: CHƯA ĐO.

4. CI 95% DAPO − GRPO: CHƯA ĐO. Nếu 200 bài Bernoulli độc lập với p≈0.5, SE một tỷ lệ là √(0.25/200)≈0.0354. Để SE khoảng 0.03 cần 278 bài; để biên CI 95% khoảng 0.03 cần khoảng 1.068 bài. SE chênh lệch ghép cặp phụ thuộc tương quan theo bài.

5. Khi dữ liệu, loss, clip, mask và reward cùng đổi, chỉ có thể so hai cấu hình tổng thể. Đối chứng tiếp theo là ablation từng thành phần trên cùng dev, revision, prompt và decoding.

6. FPR của verifier và score inflation theo họ báo động reward hacking. Reward train có thể tăng do model học cách làm verifier yếu nhận nhầm; cần chấm completion thô bằng C1.

7. RLVR phù hợp khi kiểm chứng đáp án tự động được, như số nguyên tồn kho. SFT phù hợp khi có lời giải mẫu tốt. DPO phù hợp khi có cặp câu trả lời được ưa thích hơn nhưng khó viết verifier chính xác.

Khai báo AI: Dùng OpenAI Codex để đọc repo, viết code CPU, chạy và giải thích test. Kiểm lại bằng test công khai, `run.py check CP1`–`CP4` và `evaluate.py`; chưa kiểm GPU hoặc test ẩn.
