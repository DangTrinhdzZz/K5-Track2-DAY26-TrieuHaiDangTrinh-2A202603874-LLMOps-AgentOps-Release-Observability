# Báo cáo cá nhân — Day 26 Release Observability

## 1. Thông tin

- Họ tên: Trieu Hai Dang Trinh
- MSSV: 2A202603874
- Repository: https://github.com/DangTrinhdzZz/K5-Track2-DAY26-TrieuHaiDangTrinh-2A202603874-LLMOps-AgentOps-Release-Observability
- Python: 3.12.10

## 2. CP1 — Trace agent ADK

Đã hoàn thiện TODO 2–7 trong `src/part1_adk_tracing.py`. Langfuse `auth_check()` trả về True. Lần chạy live Gemini bị treo và đã dừng; chưa có trace ID/screenshot được xác minh, cần bổ sung sau.

## 3. CP2 — Release unit và baseline

- v1 digest: `sha256:417e8368e80dc27a`
- Dataset: `ds-6f77544eda`
- Baseline: score 68.3%, category 90.0%, priority 55.0%, escalate 60.0%, JSON 95.0%, tool error 0%, p95 1074 ms, cost/item $0.000064.
- Digest chỉ gồm model, params, prompt và tools; metadata mô tả không ảnh hưởng digest.

## 4. CP3 — Evaluation gate

- Limit 10: `submission/reports/gate-inconclusive.json`, INCONCLUSIVE vì `n` dưới 15.
- Temperature experiment: `submission/reports/gate-scratch-temp.json`, FAIL vì score_drop 0.1000 vượt 0.02.

## 5. CP4 — Candidate và phát hành

v2 nhắm vào chất lượng phân loại bằng prompt có luật/ ví dụ rõ hơn. v2 đạt score 80.0%, category 95.0%, priority 55.0%, escalate 90.0%, JSON 95.0%, p95 1116 ms, cost/item $0.000080; gate PASS.

Audit offline đã ghi promoted và production cuối cùng là v2. Live traced release/PR evidence còn thiếu.

## 6. CP5 — Hotfix

Hotfix v3 làm score giảm còn 66.7%; gate FAIL do score_drop 0.1333. Audit đã ghi blocked, override-promoted và rolled-back; production cuối cùng trở về v2. Trace live và thời lượng rollback cần bổ sung.

## 7. Bonus

- B1: 3 custom tests trong `tests/test_my_canary.py`, toàn bộ test pass.
- B2: PSI `0.8007`, mức `drift`; peak v2 report ở `submission/reports/eval-v2-f372ada6-peak.json`.

## 8. Khó khăn và cách xử lý

Thiếu package Langfuse ban đầu; đã cài dependency bằng quyền mạng được cấp. Live Gemini run không hoàn tất trong thời gian chờ và không được thay thế bằng dữ liệu giả.

## 9. Tự đánh giá

Cần learner bổ sung screenshot/trace ID CP1, gate/release live evidence, PR/Actions URLs, thời lượng rollback và phần phản ánh cá nhân trước khi nộp.

## 10. Tài liệu và AI-use disclosure

Đã tham khảo README.md, CHECKPOINTS.md, RUBRIC.md, RULES.md và tài liệu SDK trong repository. AI hỗ trợ triển khai, kiểm thử, debug và rà soát; learner chịu trách nhiệm kiểm tra, giải thích và xác nhận nội dung trước khi nộp.

## Phụ lục xác minh Phase 3

- Langfuse `auth_check=True`; CP1 dừng tại Example 1 trong `runner.run()` sau khi in tiêu đề, không tạo trace ID đã xác minh. Không tiếp tục live request vì cần rotation credential sau lần lộ secret trước đó.
- Model cấu hình tồn tại trong Gemini Models API; nguyên nhân treo chưa phân biệt được giữa generation/network/export mà không dùng credential mới đã rotate.
- Formal lifecycle offline cô lập: `rel-82d0ba8832 paused` → `rel-2e339ba74f promoted` → `rel-912d4353ae blocked` → `rel-701ad7a6ee override-promoted` → `rel-ee74e2324a rolled-back`. Artifact ở `submission/evidence/formal-lifecycle/`; production cuối cùng v2.
- Audit formal có `judge_timeout=0.3`, coverage 70%, nên quyết định INCONCLUSIVE/paused đúng policy. Các report formal đều được sinh bởi CLI trong workspace tạm, không chỉnh tay.
- GitHub PR/Actions evidence và live Langfuse trace evidence chưa có; cần learner rotate keys, chạy lại CP1/CP2–CP5 live và bổ sung URL/screenshot thật.

## Phụ lục CI/CD Phase 4

- PR candidate retrospective: https://github.com/DangTrinhdzZz/K5-Track2-DAY26-TrieuHaiDangTrinh-2A202603874-LLMOps-AgentOps-Release-Observability/pull/2
- Green workflow run: https://github.com/DangTrinhdzZz/K5-Track2-DAY26-TrieuHaiDangTrinh-2A202603874-LLMOps-AgentOps-Release-Observability/actions/runs/48964167120 — manual dispatch, PASS; log tại `submission/evidence/ci-green-run-48964167120.log`.
- PR hotfix retrospective: https://github.com/DangTrinhdzZz/K5-Track2-DAY26-TrieuHaiDangTrinh-2A202603874-LLMOps-AgentOps-Release-Observability/pull/3
- Red workflow run: https://github.com/DangTrinhdzZz/K5-Track2-DAY26-TrieuHaiDangTrinh-2A202603874-LLMOps-AgentOps-Release-Observability/actions/runs/48964311092 — manual dispatch, FAIL tại `score_drop`; log tại `submission/evidence/ci-red-run-48964311092.log`.
- PR #1 được đóng vì base-branch experiment không tạo check; không dùng làm evidence PASS.
