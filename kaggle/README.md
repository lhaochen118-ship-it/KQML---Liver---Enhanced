> **Đã thay thế** bởi `tools/experiment_orchestrator` (KaggleExecutor, một tài khoản; xem `docs/KAGGLE_EXECUTION_PLAN.md`). Giữ lại để truy xuất lịch sử.

# Chạy sweep CV trên Kaggle (CPU) — mỗi chủ tài khoản tự chạy

1. Build bundle (code + ILPD + manifest commit/sha256):
   `python kaggle/build_bundle.py <kaggle_user>` → `kaggle/dist/kqml-liver-bundle/`
2. Chủ tài khoản upload dataset: `kaggle datasets create -p kaggle/dist/kqml-liver-bundle` (cập nhật: `kaggle datasets version -p ... -m "<commit>"`).
   Dataset public thì tài khoản khác chỉ cần gắn `<owner>/kqml-liver-bundle`.
3. Sinh kernel theo shard: `python kaggle/make_kernels.py <kaggle_user> <N> [configs=all] [bundle_owner]`
   → `kaggle/dist/kernels/<slug>-s<i>of<N>/` (CPU, Internet ON để pip cài pykan/pennylane/sklearn pinned).
4. Chủ tài khoản đó chạy: `kaggle kernels push -p kaggle/dist/kernels/<folder>`.
5. Lấy kết quả: `kaggle kernels output <kaggle_user>/<slug> -p out/` → chép `out/runs/*.jsonl` vào
   `experiments/E011_E012_cv_sensitivity_ablation/runs/` → `python reports/p2/aggregate_p2.py` (tự gộp các shard).

Mỗi shard ghi `ENV_shard*.json` (phiên bản Python/torch/pennylane/sklearn + manifest) để kiểm tra tính nhất quán môi trường.
Shard = chia job (branch, rep, fold) theo `k % N == i`, xác định; resume an toàn.
