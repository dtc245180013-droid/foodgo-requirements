# FoodGo — Hệ thống Đặt đồ ăn Trực tuyến

## Thông tin dự án
- **Quy mô team:** 8 người (Scrum 2 tuần/sprint)
- **Ngân sách:** Startup, tối ưu chi phí (0 USD cho công cụ RM)
- **Công cụ RM:** GitHub Issues & Projects + GitHub Actions

## Cấu trúc quản lý yêu cầu (RM)
- **NEED** → Epic issue (`feature` + `NEED-xx`) + Milestone
- **FEAT** → Issue với label `feature` (chứa Task List liên kết các UC con)
- **UC** → Issue với label `use-case`
- **SUPL** → Issue với label `non-functional` + `FURPS-*`

## Kanban Board (5 cột)
| Cột | Ý nghĩa |
|---|---|
| Backlog | Yêu cầu mới, chưa đưa vào sprint |
| In Analysis | BA đang làm rõ và viết Acceptance Criteria |
| In Development | Dev đang code (liên kết branch/PR) |
| In Review | QA đang test & review PR |
| Done | Đã merge và nghiệm thu |

## Traceability
- Liên kết `NEED → FEAT → UC` bằng Task List (`- [ ] #ID`) và `FEAT ID:` trong body UC.
- Kiểm tra tự động mỗi tuần bằng GitHub Actions (`.github/workflows/check-traceability.yml`).
- Tích hợp CI/CD + AI Pipeline (`.github/workflows/ci-ai-rm-pipeline.yml`).
