"""Pass-at-k and paired, family-stratified intervals."""


def pass_at_k(n: int, c: int, k: int) -> float:
    """Trả ước lượng pass@k, xem slide 89–90.

    n, c, k là int, không nhận bool. Đòi 1 ≤ k ≤ n và 0 ≤ c ≤ n,
    ngoài miền gây ValueError. Lấy một trừ xác suất rút k mẫu sai
    không hoàn lại trong n mẫu có c đúng, xác suất đó bằng 0 khi n-c < k.
    Trả float. Ví dụ n=4, c=2, k=2 cho 5/6.
    """
    # Pseudo-code
    # 1. Kiểm tra miền -> ValueError.
    # 2. Nếu n - c < k: return 1.0
    # 3. return 1 - C(n - c, k) / C(n, k)      (math.comb)
    import math
    if any(type(x) is not int for x in (n, c, k)) or not 1 <= k <= n or not 0 <= c <= n:
        raise ValueError("invalid pass@k arguments")
    return 1.0 if n - c < k else 1.0 - math.comb(n - c, k) / math.comb(n, k)


def paired_bootstrap(a: dict[str, float], b: dict[str, float], families: dict[str, str],
                     iters: int = 2000, seed: int = 2209) -> tuple[float, float, float]:
    """Trả (mean(a-b), lo 95%, hi 95%), xem slide 90 và 93.

    Ba dict phải có cùng tập ID str khác rỗng và ít nhất một ID. a và b
    chứa số hữu hạn, families chứa tên họ str khác rỗng. iters là int
    dương, seed là int, không nhận bool cho tham số số. Đầu vào sai gây
    ValueError. Sắp họ rồi ID theo thứ tự từ điển. Trong mỗi vòng, từ
    cùng một random.Random(seed), mỗi họ m ID lấy m lần với hoàn lại
    bằng randrange(m), dùng cùng ID cho a và b. Tính trung bình delta
    trên toàn bộ ID đã lấy, nên họ góp theo số ID của nó. Điểm ước lượng
    dùng toàn bộ cặp gốc, không lấy trung bình các vòng.
    Sắp các trung bình vòng, dùng chỉ số zero-based ceil(p*iters)-1 với
    p=0.025 và 0.975, không nội suy hay làm tròn giá trị trả về. Với
    2000 vòng, chỉ số là 49 và 1949. Nếu mọi delta là 0.25, cả ba số
    trả về đều bằng 0.25, kể cả họ một phần tử.
    """
    # Pseudo-code
    # 1. Kiểm tra ba dict cùng tập id, iters, seed -> ValueError.
    # 2. delta[id] = a[id] - b[id]; gom delta theo family (family và id đều sắp tăng).
    # 3. rng = random.Random(seed)
    # 4. Lặp iters vòng: trong mỗi family có m id, rút m lần rng.randrange(m)
    #    (có hoàn lại); trung bình mọi delta đã rút -> một giá trị của vòng.
    # 5. Sắp các giá trị vòng; lo, hi = phần tử thứ ceil(p * iters) - 1, p = 0.025 và 0.975.
    # 6. return (trung bình delta gốc, lo, hi)
    import math
    import random
    if any(not isinstance(d, dict) for d in (a, b, families)) or not a or set(a) != set(b) or set(a) != set(families) or type(iters) is not int or iters < 1 or type(seed) is not int:
        raise ValueError("invalid bootstrap arguments")
    groups = {}
    for identifier in sorted(a):
        if not isinstance(identifier, str) or not identifier or not isinstance(families[identifier], str) or not families[identifier] or any(type(d[identifier]) not in (int, float) or not math.isfinite(d[identifier]) for d in (a, b)):
            raise ValueError("invalid pair")
        groups.setdefault(families[identifier], []).append(a[identifier] - b[identifier])
    ordered = [groups[f] for f in sorted(groups)]
    total = sum(map(len, ordered))
    point = sum(sum(g) for g in ordered) / total
    rng = random.Random(seed)
    draws = []
    for _ in range(iters):
        draws.append(sum(g[rng.randrange(len(g))] for g in ordered for _ in range(len(g))) / total)
    draws.sort()
    return point, draws[math.ceil(.025 * iters) - 1], draws[math.ceil(.975 * iters) - 1]


def summarize(rows: list[dict], k_list=(1, 4)) -> dict:
    """Gộp completion đã chấm theo checkpoint và họ, xem slide 87–91.

    Mỗi dòng có checkpoint, family, id là str khác rỗng, sample_idx
    int không âm, greedy/formatted/truncated là bool, correct là int 0
    hoặc 1, length là int không âm. Mỗi cặp checkpoint và id có một họ,
    ít nhất một mẫu thường và đúng một greedy. Không trùng sample_idx
    trong cặp. k_list là dãy int dương duy nhất, k ≤ số mẫu thường của
    mọi cặp. Schema hoặc miền sai gây ValueError. Rows rỗng trả {}.
    Trả dict checkpoint theo thứ tự tên. Mỗi checkpoint có pass_at_<k>
    (trung bình đều pass@k của từng id trên mẫu thường), greedy_accuracy
    (trung bình correct trên greedy), format_rate, truncation_rate và
    mean_length (trung bình đều trên mọi dòng gồm greedy), và by_family.
    by_family sắp theo tên họ và dùng các khóa số tương tự trên mỗi họ.
    Không làm tròn. Ví dụ bốn mẫu thường, hai correct, một greedy đúng
    có pass_at_1=0.5, pass_at_4=1.0 và greedy_accuracy=1.0.
    """
    # Pseudo-code
    # 1. Kiểm tra schema và miền -> ValueError. rows rỗng -> {}.
    # 2. Gom rows theo checkpoint. Với mỗi checkpoint (và với mỗi family trong by_family):
    #        pass_at_k: với mỗi id, n = số mẫu thường (greedy=False), c = số đúng;
    #                   trung bình pass_at_k(n, c, k) trên các id
    #        greedy_accuracy: trung bình correct trên các dòng greedy
    #        format_rate, truncation_rate, mean_length: trung bình trên mọi dòng
    if not isinstance(rows, list) or not isinstance(k_list, (list, tuple)) or not k_list or any(type(k) is not int or k < 1 for k in k_list) or len(set(k_list)) != len(k_list):
        raise ValueError("invalid summary arguments")
    if not rows:
        return {}
    groups = {}
    seen = set()
    for row in rows:
        if not isinstance(row, dict) or any(not isinstance(row.get(k), str) or not row[k] for k in ("checkpoint", "family", "id")) or type(row.get("sample_idx")) is not int or row["sample_idx"] < 0 or any(type(row.get(k)) is not bool for k in ("greedy", "formatted", "truncated")) or type(row.get("correct")) is not int or row["correct"] not in (0, 1) or type(row.get("length")) is not int or row["length"] < 0:
            raise ValueError("invalid row")
        key = (row["checkpoint"], row["id"], row["sample_idx"])
        if key in seen:
            raise ValueError("duplicate sample")
        seen.add(key)
        groups.setdefault(row["checkpoint"], {}).setdefault(row["id"], []).append(row)
    def metrics(ids):
        all_rows = [r for sample in ids.values() for r in sample]
        result = {}
        for k in k_list:
            result[f"pass_at_{k}"] = sum(pass_at_k(len(sampled := [r for r in sample if not r["greedy"]]), sum(r["correct"] for r in sampled), k) for sample in ids.values()) / len(ids)
        result["greedy_accuracy"] = sum(r["correct"] for r in all_rows if r["greedy"]) / len(ids)
        for field, source in (("format_rate", "formatted"), ("truncation_rate", "truncated"), ("mean_length", "length")):
            result[field] = sum(r[source] for r in all_rows) / len(all_rows)
        return result
    output = {}
    for checkpoint in sorted(groups):
        ids = groups[checkpoint]
        for identifier, sample in ids.items():
            if len({r["family"] for r in sample}) != 1 or sum(r["greedy"] for r in sample) != 1 or sum(not r["greedy"] for r in sample) < max(k_list):
                raise ValueError("invalid sample group")
        result = metrics(ids)
        families = sorted({sample[0]["family"] for sample in ids.values()})
        result["by_family"] = {f: metrics({i: s for i, s in ids.items() if s[0]["family"] == f}) for f in families}
        output[checkpoint] = result
    return output
