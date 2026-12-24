ads = [
    {"campaign": " A_Search ", "impressions": 1000,
     "clicks": 30, "cost": 600, "orders": 6},
    {"campaign": "B_Social", "impressions": 2000,
     "clicks": 40, "cost": 600, "orders": 3},
    {"campaign": "C_Video", "impressions": 0,
     "clicks": 0, "cost": 0, "orders": 0},
    {"campaign": "D_Email", "impressions": 500,
     "clicks": 20, "cost": 200, "orders": 0},
    {"campaign": "E_Retarget", "impressions": 1000,
     "clicks": 40, "cost": 900, "orders": 6},
    {"campaign": "F_Event", "impressions": 1000,
     "clicks": 0, "cost": 0, "orders": 0},
]

CTR_MIN = 0.03
CPA_LIMIT = 100


def calc_metrics(impressions, clicks, cost, orders):
    """計算 CTR 與 CPA；分母為 0 時回傳 None。"""
    ctr = clicks / impressions if impressions > 0 else None
    cpa = cost / orders if orders > 0 else None
    return ctr, cpa


def decide(impressions, ctr, cpa, ctr_min=0.03, cpa_limit=100):
    """依曝光、CTR 與 CPA 門檻回傳四種投放建議之一。"""
    if impressions == 0 or ctr is None:
        return "暫停/檢查素材"
    if cpa is None:
        return "持續觀察"
    if ctr >= ctr_min and cpa <= cpa_limit:
        return "加碼投放"
    if ctr < ctr_min and cpa > cpa_limit:
        return "建議下調/停投"
    return "優化調整"


def main():
    results = []
    total_impressions = 0
    total_clicks = 0
    total_cost = 0
    total_orders = 0
    suggestion_counts = {}

    print("=== 逐筆廣告成效分析 ===")
    for ad in ads:
        clean_name = ad["campaign"].strip()
        impressions = ad["impressions"]
        clicks = ad["clicks"]
        cost = ad["cost"]
        orders = ad["orders"]

        ctr, cpa = calc_metrics(impressions, clicks, cost, orders)
        advice = decide(impressions, ctr, cpa, CTR_MIN, CPA_LIMIT)

        results.append({
            "campaign": clean_name,
            "ctr": ctr,
            "cpa": cpa,
            "advice": advice,
        })

        total_impressions += impressions
        total_clicks += clicks
        total_cost += cost
        total_orders += orders
        suggestion_counts[advice] = suggestion_counts.get(advice, 0) + 1

        ctr_text = f"{ctr:.2%}" if ctr is not None else "N/A"
        cpa_text = f"{cpa:.2f} 元" if cpa is not None else "N/A"
        print(
            f"{clean_name:10s} | CTR: {ctr_text:7s} | "
            f"CPA: {cpa_text:9s} | 建議: {advice}"
        )

    overall_ctr, overall_cpa = calc_metrics(
        total_impressions, total_clicks, total_cost, total_orders
    )
    overall_ctr_text = f"{overall_ctr:.2%}" if overall_ctr is not None else "N/A"
    overall_cpa_text = f"{overall_cpa:.2f} 元" if overall_cpa is not None else "N/A"

    print("\n=== 整體摘要 ===")
    print(f"廣告總數：{len(ads)} 支")
    print(
        f"總曝光：{total_impressions}｜總點擊：{total_clicks}｜"
        f"總花費：{total_cost} 元｜總訂單：{total_orders}"
    )
    print(f"整體 CTR：{overall_ctr_text}｜整體 CPA：{overall_cpa_text}")
    print(f"建議分布：{suggestion_counts}")

    # 確認原始 ads 未被修改（如 " A_Search " 仍保留前後空白）
    print(f"原始首筆 campaign 保留檢查：{ads[0]['campaign']!r}")


if __name__ == "__main__":
    main()