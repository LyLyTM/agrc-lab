# agrc-lab

Census và kiểm chứng nội bộ số liệu abstract **A-GRC: Active Geometric
Risk Control for GUI Agent Grounding** (arXiv:2612.44889, nộp
28/12/2026; Weile Gong, Zijian Lu, Jiahao Zheng, Yiping Zuo, Weijun
Wang, Xin He, Weibei Fan, Fu Xiao, Shi Jin). Lab này **không tái lập
hệ gốc**; nó hình thức hoá những gì abstract công bố bằng số học
chính xác (`fractions.Fraction`, thư viện chuẩn thuần), tách rõ chặn
suy ra được, mô hình đồ chơi, và điều abstract không nêu.

## Số liệu abstract dùng ở đây

- A-GRC: khung black-box không huấn luyện, không hiệu chuẩn cho GUI
  grounding; hai probe kiểm chứng bằng chứng thị giác (cắt ảnh
  equivariance không gian + xoá cục bộ phản thực), gộp bằng điểm rủi
  ro Noisy-OR không bù trừ, điều khiển Lagrangian một tham số.
- **3.388 instance** ScreenSpot-Pro + MMBench-GUI L2-Advanced với
  Qwen3.5-9B: ScreenSpot-Pro **+9,55 điểm** so với Direct, độ chính
  xác gộp **71,81%** so với **71,55%** của BAMI, cắt token thị giác
  **42,4%** và **45,4%** trên hai benchmark.
- Chuyển zero-tuning sang DeepSeek-V4.1-Flash: ScreenSpot-Pro
  **+23,66 điểm**, **57,75%** so với **58,25%** của BAMI
  (p = 0,580), dùng ít hơn **42,3%** lượt gọi API thị giác.
- Abstract không nêu: độ chính xác tuyệt đối Qwen trên từng
  benchmark, chia 3.388 instance theo benchmark, token cắt so với
  mốc nào (BAMI hay Direct), số token tuyệt đối, số cặp bất đồng
  (discordant) cho kiểm định ghép cặp, hay độ trễ.

## Phát hiện chính

1. **Thắng BAMI đúng 9 instance**: 71,81% và 71,55% của 3.388 chỉ
   khớp duy nhất với 2.433 và 2.424 câu đúng — chênh ròng **9
   instance** (0,2656 điểm chính xác). Ý nghĩa thống kê phụ thuộc
   hoàn toàn vào số cặp bất đồng không được công bố: 9–0 cho
   p = 0,0039, nhưng chỉ cần tổng bất đồng ≥ 19 (ví dụ 14–5) là
   p > 0,05; bất đồng 59–50 cho p = 0,44. Con số gộp một mình
   không chứng minh được hơn BAMI.
2. **"Comparable" không phải tương đương**: 57,75 vs 58,25 điểm với
   p = 0,580 hàm ý SE ≈ 0,90 điểm, CI 95% cho chênh lệch là
   **[−2,27; +1,27] điểm** — biên tương đương ±1 điểm chưa được
   thiết lập; dữ liệu vẫn tương thích với việc kém BAMI hơn 2 điểm.
3. **Direct của DeepSeek hàm ý 34,09%** (57,75 − 23,66): +23,66
   điểm xoá **35,90%** lỗi gốc. Cùng phương pháp chỉ +9,55 điểm
   trên Qwen — gain DeepSeek gấp **2,48×**, nhưng abstract giấu độ
   chính xác tuyệt đối Qwen nên không biết phần chênh do trần
   (ceiling) hay do backbone: +9,55 điểm từ nền 30% chỉ xoá 13,6%
   lỗi, từ nền 60% xoá 23,9%.
4. **Phía chi phí mới là tuyên bố mạnh**: token còn lại 57,6% và
   54,6%; lượt gọi API còn 57,7%. Tính theo mỗi câu đúng, DeepSeek
   dùng **0,582×** lượt gọi của BAMI (ít hơn 41,8%) dù độ chính
   xác thấp hơn 0,50 điểm. Nếu token cắt so với BAMI thì độ chính
   xác trên token tăng 1,74–1,84× — nhưng abstract không nói rõ
   mốc so sánh token, nên đây là chặn dưới giả định, không phải dữ
   liệu.
5. **Gộp 71,81% không xác định được từng benchmark**: cùng một con
   số gộp tương thích với ScreenSpot 50% + MMBench 93,62% (trọng
   số bằng nhau) hay ScreenSpot 70% + MMBench 72,41%. Gain
   +9,55 điểm chỉ nêu cho ScreenSpot-Pro; MMBench-GUI có thể tăng
   ít, đứng yên, hay giảm mà vẫn khớp mọi con số đã công bố.
6. **Đồ chơi Noisy-OR**: một probe rủi ro 0,9 áp đảo mọi probe còn
   lại (kết quả ≥ 0,9 bất kể phần còn lại sạch); hai probe 0,5 cho
   0,75, bốn probe 0,5 cho 0,9375 — tính không bù trừ nghĩa là
   bằng chứng tốt không cứu được một vi phạm hình học lớn, đúng
   thiết kế nhưng cũng nghĩa là một probe nhiễu duy nhất có thể
   kích hoạt leo thang chi phí.

## Chạy

```bash
python3 -m unittest discover -s tests -v   # 15 test
python3 benchmarks/run_benchmarks.py       # 7 bảng census
```

## English summary

Exact-arithmetic census of the A-GRC abstract (arXiv:2612.44889):
training-free geometric verification for GUI grounding over 3,388
instances. The pooled 71.81% vs 71.55% over BAMI implies exactly
2,433 vs 2,424 correct — a net of 9 instances whose significance
vanishes once discordant pairs reach 19. The DeepSeek "comparable"
57.75% vs 58.25% (p = 0.580) implies a 95% CI of [-2.27, +1.27] pp,
not +-1 pp equivalence, while calls per correct answer fall to
0.582x of BAMI. Toy Noisy-OR aggregation included; standard library
only.
