"""Sinh MUC_LUC.md cho nhánh handoff zip. Liệt kê MỌI file, 2 góc nhìn: theo lớp thư mục và theo dòng thời gian."""
import sys, re, hashlib, json
from pathlib import Path

root = Path(sys.argv[1])          # thư mục repo của nhánh
pkg = root / "KQML-Liver-Enhanced-Handoff"
out = root / "MUC_LUC.md"

files = sorted(p.relative_to(pkg).as_posix() for p in pkg.rglob("*") if p.is_file())

# Thứ tự thời gian của các phase/round
PHASES = ["INIT", "P0", "P1", "P2", "P3", "P4", "P5", "P52", "P53", "P54", "P55"] + [f"P55R{i}" for i in range(2, 12)]
PH_DESC = {
    "INIT": "Khởi tạo: audit ban đầu, smoke test, provenance",
    "P0": "P0 — Research Master Plan, chọn chiến lược",
    "P1": "P1 — Audit & tái lập (surrogate) bài báo gốc KQML-Liver",
    "P2": "P2 — Literature & synthetic structure benchmark, WDBC dev",
    "P3": "P3 — Mechanism probes (CORR/ALIAS/HEAD/WIDTH/ILPD)",
    "P4": "P4 — Idea bank, lý thuyết, chọn 3 track RCSC/SIA/IWMB",
    "P5": "P5 — Screen RCSC/SIA/IWMB, hidden-world counterexample (FAIL)",
    "P52": "P5.2 — Smooth hidden worlds, support-aware LP intervals, acquisition (FAIL)",
    "P53": "P5.3 — Ordinal witness, prior-shift transport, affine geometry ILPD",
    "P54": "P5.4 — Ordinal grid/high-dim/stratified (đóng nhánh ordinal)",
    "P55": "P5.5-RP R1 — RF chống duplicate shortcut, minimax pilot allocation",
    "P55R2": "P5.5-RP R2 — Model merging (local matching + ridge)",
    "P55R3": "P5.5-RP R3 — Mask observation-order dưới MCAR",
    "P55R4": "P5.5-RP R4 — Finite-horizon GD ambiguity, frozen-NTK",
    "P55R5": "P5.5-RP R5 — Plasticity dài hạn, stochastic quadratic",
    "P55R6": "P5.5-RP R6 — TTA two-world ambiguity, TENT",
    "P55R7": "P5.5-RP R7 — Noisy-label sample selection (MEE)",
    "P55R8": "P5.5-RP R8 — Tái lập missingness-shift (Zhou 2023)",
    "P55R9": "P5.5-RP R9 — Conformal với delayed feedback",
    "P55R10": "P5.5-RP R10 — Audit hồi cứu (không fit mới)",
    "P55R11": "P5.5-RP R11 — Source contract audit TabFSBench (mới nhất)",
}
LAYER_DESC = {
    "(gốc)": "Điểm vào & trạng thái hiện hành của gói chuyển giao",
    "00_project_context": "Bối cảnh dự án, Master Prompt (V3.1/V3.2/V3.3), mục 23 mới",
    "01_original_research": "Audit ban đầu bài báo gốc",
    "02_research_master_plan": "Research Master Plan, gate, chiến lược A–E",
    "03_literature": "Literature triage, prior-art theo từng phase",
    "04_initialization": "Khởi tạo môi trường, smoke test, chính sách dữ liệu/split",
    "05_research_questions": "Registry câu hỏi nghiên cứu",
    "06_ideas": "Idea bank và quyết định chọn ý tưởng theo phase",
    "07_hypotheses": "Hypotheses theo phase",
    "08_theory": "Phân tích toán/lý thuyết theo phase",
    "09_datasets": "Dữ liệu ILPD gốc, đặc tả benchmark tổng hợp",
    "11_methods": "Registry phương pháp, method portfolio",
    "12_experiments": "Toàn bộ thí nghiệm: protocol, script, log, kết quả thô (theo phase/round)",
    "13_results": "Kết quả của notebook gốc (test metrics, training log)",
    "14_findings": "Registry findings (F001–F165)",
    "15_negative_results": "Negative results",
    "16_contributions": "Trạng thái đóng góp (contribution)",
    "17_claim_evidence": "Ma trận claim ↔ evidence",
    "18_decision_history": "Decision log",
    "19_phase_reports": "Báo cáo từng phase/round",
    "20_source_code": "Notebook mã nguồn gốc KQML-Liver",
    "22_next_actions": "Việc tiếp theo",
    "23_transfer": "Hồ sơ chuyển giao, snapshot lịch sử, script kiểm tra toàn vẹn",
}

def size(rel):
    b = (pkg / rel).stat().st_size
    return f"{b/1e6:.1f} MB" if b >= 1e6 else (f"{b/1e3:.1f} kB" if b >= 1e3 else f"{b} B")

def phase_of(rel):
    parts = rel.split("/")
    if parts[0] == "12_experiments" and len(parts) > 2:
        return parts[1]
    name = parts[-1]
    m = re.match(r"(P55R\d+|P5\d|P\d|INIT)(?=[_.])", name)
    return m.group(1) if m else None

def link(rel):
    return f"[`{rel}`](KQML-Liver-Enhanced-Handoff/{rel.replace(' ', '%20').replace('(', '%28').replace(')', '%29')})"

L = []
L.append("# MỤC LỤC — Nhánh handoff ZIP (P5.5-RP Round 11, Master Prompt V3.3)\n")
L.append(f"Tổng số file trong gói: **{len(files)}** (568 file có SHA-256 trong `HANDOFF_MANIFEST.json` + chính file manifest). "
         "Mục lục này sinh tự động bởi `tools/gen_index.py` và được kiểm tra: mọi file đều xuất hiện trong Phần 2.\n")
L.append("Gói được giữ **nguyên vẹn byte-by-byte** trong thư mục `KQML-Liver-Enhanced-Handoff/` để `23_transfer/verify_handoff.py` vẫn chạy được "
         "(`python KQML-Liver-Enhanced-Handoff/23_transfer/verify_handoff.py` → `Verified 568/568`). Việc sắp xếp được thể hiện qua mục lục này, không di chuyển file.\n")

# Phần 1: lộ trình đọc
L.append("## Phần 1 — Lộ trình đọc đề xuất\n")
steps = [
    ("README_CHUYEN_GIAO.md", "Điểm bắt đầu của gói"),
    ("RESEARCH_STATE.md", "Trạng thái hiện hành (P55R11) + lịch sử trạng thái"),
    ("EXECUTIVE_SUMMARY.md", "Tóm tắt điều hành"),
    ("PROMPT_TIEP_TUC.md", "Prompt để tiếp tục ở chat mới"),
    ("00_project_context/V3.3_NEW_SECTION_23.md", "Mục 23 mới của Master Prompt V3.3"),
    ("02_research_master_plan/RESEARCH_MASTER_PLAN.md", "Kế hoạch tổng"),
    ("23_transfer/HO_SO_CHUYEN_GIAO.md", "Hồ sơ chuyển giao"),
    ("19_phase_reports/P55R11_REPORT.md", "Báo cáo round mới nhất"),
    ("14_findings/REGISTRY.md", "Findings"),
    ("17_claim_evidence/CLAIM_EVIDENCE.md", "Claim ↔ evidence"),
    ("22_next_actions/NEXT_ACTIONS.md", "Việc tiếp theo"),
]
for i, (f, d) in enumerate(steps, 1):
    assert f in files, f
    L.append(f"{i}. {link(f)} — {d}")
L.append("")

# Phần 2: theo lớp thư mục (đầy đủ)
L.append("## Phần 2 — Toàn bộ file theo lớp thư mục\n")
groups = {}
for f in files:
    top = f.split("/")[0] if "/" in f else "(gốc)"
    groups.setdefault(top, []).append(f)
order = ["(gốc)"] + sorted(k for k in groups if k != "(gốc)")
listed = set()
for g in order:
    fl = groups[g]
    L.append(f"### {g} — {LAYER_DESC.get(g, '')} ({len(fl)} file)\n")
    if g == "12_experiments":
        sub = {}
        for f in fl:
            p = f.split("/")
            sub.setdefault(p[1] if len(p) > 2 else "(chung)", []).append(f)
        for s in ["(chung)"] + [p for p in PHASES if p in sub]:
            L.append(f"#### 12_experiments/{s} — {PH_DESC.get(s, 'Tài liệu chung cho các thí nghiệm')} ({len(sub[s])} file)\n")
            L.append("| File | Kích thước |\n|---|---|")
            for f in sub[s]:
                L.append(f"| {link(f)} | {size(f)} |"); listed.add(f)
            L.append("")
        assert sum(len(v) for v in sub.values()) == len(fl)
    else:
        def key(f):
            ph = phase_of(f)
            return (PHASES.index(ph) if ph in PHASES else -1, f)
        L.append("| File | Phase | Kích thước |\n|---|---|---|")
        for f in sorted(fl, key=key):
            L.append(f"| {link(f)} | {phase_of(f) or '—'} | {size(f)} |"); listed.add(f)
        L.append("")
assert listed == set(files), set(files) - listed

# Phần 3: dòng thời gian
L.append("## Phần 3 — Dòng thời gian: mỗi phase/round gồm những file nào\n")
L.append("Thứ tự đúng theo thời gian (lưu ý tên file sắp xếp theo chữ cái sẽ đặt P55R10/R11 trước P55R2 — bảng này sửa lại thứ tự đó). "
         "Snapshot lịch sử trong `23_transfer/` không tính vào đây.\n")
L.append("| # | Phase/Round | Báo cáo | Lý thuyết | Prior-art | Ideas | Hypotheses | Thí nghiệm |\n|---|---|---|---|---|---|---|---|")
for i, ph in enumerate(PHASES, 1):
    def pick(folder):
        r = [f for f in files if f.startswith(folder + "/") and phase_of(f) == ph and "snapshot" not in f]
        return "<br>".join(link(x) for x in r) or "—"
    nexp = len([f for f in files if f.startswith(f"12_experiments/{ph}/")])
    exp = f"`12_experiments/{ph}/` ({nexp} file)" if nexp else "—"
    L.append(f"| {i} | **{ph}** — {PH_DESC[ph]} | {pick('19_phase_reports')} | {pick('08_theory')} | {pick('03_literature')} | {pick('06_ideas')} | {pick('07_hypotheses')} | {exp} |")
L.append("")

man = json.loads((pkg / "HANDOFF_MANIFEST.json").read_text(encoding="utf-8"))
L.append("## Phần 4 — Thông tin manifest\n")
for k in ["version", "date", "master_prompt", "strategy", "phase", "gate", "findings", "hypotheses", "ideas"]:
    if k in man:
        L.append(f"- **{k}**: {str(man[k])[:300]}")
L.append("")
out.write_text("\n".join(L) + "\n", encoding="utf-8")
print(f"OK: {len(files)} files listed -> {out}")
