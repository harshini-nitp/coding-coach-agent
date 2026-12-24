import json
from agent import ask_coach

TEST_CASES = [
    {
        "name": "Sliding Window - Missing While Shrink (Buggy)",
        "expected_buggy": True,
        "expected_pattern": "Sliding Window",
        "prompt": "Problem: Max length subarray with sum <= k.\ndef max_len(nums, k):\n    l = s = best = 0\n    for r in range(len(nums)):\n        s += nums[r]\n        if s > k:\n            s -= nums[l]; l += 1\n        best = max(best, r - l + 1)\n    return best"
    },
    {
        "name": "Two Pointers - Off-by-One Loop (Buggy)",
        "expected_buggy": True,
        "expected_pattern": "Two Pointers",
        "prompt": "Problem: 1-indexed sorted Two Sum (distinct indices).\ndef two_sum(nums, t):\n    l, r = 0, len(nums)-1\n    while l <= r:\n        if nums[l]+nums[r] == t: return [l+1, r+1]\n        elif nums[l]+nums[r] < t: l += 1\n        else: r -= 1\n    return []"
    },
    {
        "name": "Two Pointers - Valid Solution (Clean)",
        "expected_buggy": False,
        "expected_pattern": "Two Pointers",
        "prompt": "Problem: 1-indexed sorted Two Sum (distinct indices).\ndef two_sum(nums, t):\n    l, r = 0, len(nums)-1\n    while l < r:\n        if nums[l]+nums[r] == t: return [l+1, r+1]\n        elif nums[l]+nums[r] < t: l += 1\n        else: r -= 1\n    return []"
    },
    {
        "name": "Dynamic Programming - Missing Base Case (Buggy)",
        "expected_buggy": True,
        "expected_pattern": "Dynamic Programming",
        "prompt": "Problem: Climb stairs (1 or 2 steps). Return ways for n >= 1.\ndef climb(n):\n    dp = [0]*(n+1)\n    dp[1], dp[2] = 1, 2\n    for i in range(3, n+1):\n        dp[i] = dp[i-1] + dp[i-2]\n    return dp[n]"
    }
]

if __name__ == "__main__":
    results = []
    bug_hits = 0
    tool_hits = 0

    for tc in TEST_CASES:
        out = ask_coach(tc["prompt"])
        fb = out["feedback"]
        tools = out["tools_called"]

        bug_ok = (fb["is_buggy"] == tc["expected_buggy"])
        tools_ok = ("run_python_code" in tools and "retrieve_interview_notes" in tools)

        bug_hits += int(bug_ok)
        tool_hits += int(tools_ok)

        results.append({
            "test_case": tc["name"],
            "bug_detection_correct": bug_ok,
            "both_tools_triggered": tools_ok,
            "latency_ms": out["latency_ms"],
            "pattern_detected": fb["pattern_detected"],
        })
        print(f"[{'PASS' if bug_ok and tools_ok else 'FAIL'}] {tc['name']} ({out['latency_ms']} ms)")

    avg_latency = round(sum(r["latency_ms"] for r in results) / len(results), 2)
    summary = {
        "total_cases": len(TEST_CASES),
        "bug_detection_accuracy": f"{(bug_hits / len(TEST_CASES)) * 100:.0f}%",
        "tool_routing_accuracy": f"{(tool_hits / len(TEST_CASES)) * 100:.0f}%",
        "avg_latency_ms": avg_latency,
        "details": results,
    }

    with open("eval_report.json", "w") as f:
        json.dump(summary, f, indent=2)

    print("\nSaved eval_report.json:", json.dumps({k: v for k, v in summary.items() if k != "details"}, indent=2))
