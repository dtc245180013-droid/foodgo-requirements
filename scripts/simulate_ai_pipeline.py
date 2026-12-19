"""
Mô phỏng AI + CI/CD Pipeline cho Quản lý Yêu cầu (Bài 3 - Mục 5.8).
- Nếu có biến môi trường ANTHROPIC_API_KEY, có thể gọi API thật.
- Nếu không có API key, chạy bộ phân loại mô phỏng (deterministic) để demo trên 3 issue mẫu.
"""
import argparse
import json
import os
import urllib.request

ISSUE_HISTORY_ASSIGNEES = {
    "feature": "ba-lead",
    "use-case": "ba-member-1",
    "bug": "dev-oncall",
    "non-functional": "tech-lead",
}


def classify_with_simulation(title: str, body: str) -> dict:
    text = f"{title} {body}".lower()
    if "[bug]" in text or "lỗi" in text or "crash" in text or "fail" in text:
        issue_type = "bug"
        priority = "P0-Critical"
    elif "supl" in text or "hiệu năng" in text or "bảo mật" in text or "ccu" in text or "ms" in text:
        issue_type = "non-functional"
        priority = "P1-High"
    elif "[feat]" in text or "tính năng" in text:
        issue_type = "feature"
        priority = "P1-High"
    else:
        issue_type = "use-case"
        priority = "P2-Medium" if "gợi ý" in text or "đánh giá" in text else "P1-High"

    return {
        "type": issue_type,
        "priority": priority,
        "suggested_assignee": ISSUE_HISTORY_ASSIGNEES[issue_type],
    }


def classify_with_anthropic(title: str, body: str, api_key: str) -> dict:
    prompt = (
        "Analyze this issue title and body. Return ONLY a JSON object with keys: "
        "type (feature/use-case/bug/non-functional), priority (P0-Critical/P1-High/P2-Medium/P3-Low), "
        "suggested_assignee (ba-lead/ba-member-1/dev-oncall/tech-lead).\n"
        f"Title: {title}\nBody: {body}"
    )
    payload = json.dumps({
        "model": "claude-sonnet-4-20250514",
        "max_tokens": 150,
        "messages": [{"role": "user", "content": prompt}],
    }).encode("utf-8")
    req = urllib.request.Request(
        "https://api.anthropic.com/v1/messages",
        data=payload,
        headers={
            "x-api-key": api_key,
            "anthropic-version": "2023-06-01",
            "content-type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        text = data["content"][0]["text"].strip()
        return json.loads(text)


def run_demo():
    sample_issues = [
        {
            "number": 101,
            "title": "[UC] Khách hàng hủy đơn hàng trước khi quán xác nhận",
            "body": "Là một khách hàng, tôi muốn hủy đơn hàng nếu quán chưa nhận đơn. FEAT ID: FEAT-01",
        },
        {
            "number": 102,
            "title": "[BUG] Crash ứng dụng khi thanh toán bằng ví MoMo trên iOS",
            "body": "Lỗi xảy ra ở bước xác nhận OTP, app tự đóng.",
        },
        {
            "number": 103,
            "title": "[SUPL] Đảm bảo thời gian phản hồi tìm kiếm quán ăn dưới 1.5s",
            "body": "Hiệu năng hệ thống phải chịu tải 3000 CCU vào giờ trưa.",
        },
    ]

    api_key = os.environ.get("ANTHROPIC_API_KEY", "").strip()
    mode = "Anthropic API" if api_key else "Local Python Simulation"
    print(f"=== Running CI/CD + AI RM Pipeline Demo ({mode}) ===")

    for issue in sample_issues:
        result = (
            classify_with_anthropic(issue["title"], issue["body"], api_key)
            if api_key
            else classify_with_simulation(issue["title"], issue["body"])
        )
        print(f"\nIssue #{issue['number']}: {issue['title']}")
        print(f"  -> AI Classification : {json.dumps(result, ensure_ascii=False)}")
        print(f"  -> GitHub CLI action : gh issue edit {issue['number']} --add-label \"{result['type']},{result['priority']}\" --add-assignee \"{result['suggested_assignee']}\"")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", default="demo", choices=["demo", "github-issue"])
    parser.add_argument("--title", default="")
    parser.add_argument("--body", default="")
    parser.add_argument("--issue-number", default="0")
    args = parser.parse_args()

    if args.mode == "demo":
        run_demo()
    else:
        api_key = os.environ.get("ANTHROPIC_API_KEY", "").strip()
        res = classify_with_anthropic(args.title, args.body, api_key) if api_key else classify_with_simulation(args.title, args.body)
        print(json.dumps(res, ensure_ascii=False))
