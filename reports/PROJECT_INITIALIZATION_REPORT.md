# Project Initialization Report (Phase 0)

Ngày: 2026-12-09 · Branch: `claude/stoic-thompson-a47ovf`

## 1. Nguồn gốc
| Mục | Giá trị |
|---|---|
| Repo gốc | https://github.com/nhatlong113/KQML-Liver |
| Commit gốc (HEAD khi clone) | `c49b57f15581905b861d783fbd653cd25b57d366` (2026-11-13, "Delete IndianLiverPatientDataset(ILPD).csv") |
| HEAD gốc chứa | README.md, paper PDF, `assets/` (5 hình + temp.md 1 byte) |
| Đã bị xoá ở HEAD gốc, khôi phục từ history | `IndianLiverPatientDataset(ILPD).csv` (từ `c49b57f^`), `1-82-80.ipynb` (từ `2e0a1d5^`), `LICENSE` Apache-2.0 (từ `c901576^`) |
| Notebook người dùng cung cấp | `original/notebooks/kqml-liver.ipynb` (Kaggle, Python 3.10.22; psi 0.502, 223 epochs) |
| Repo đích trước khi khởi tạo | 1 commit `2b893ae` ("Create README", README 1 byte) — không có công việc nào bị ghi đè |

## 2. Checksums (sha256)
| File | sha256 |
|---|---|
| `data/raw/IndianLiverPatientDataset(ILPD).csv` | `087742ae192b7391e194eba5b332cadbc230a7f847289a6a1684539a7905bac3` |
| `original/notebooks/kqml-liver.ipynb` | `f6c88f2dc91ef1a9524eb44fc5340724f863726e33237c08f0b126a35bcc7542` |
| `original/notebooks/1-82-80_from_git_history.ipynb` | `e511a77bd9d2f69cfbc689adac018d0e8e531e05a92c751b2d9da86e82fbe483` |
| `original/KQML-Liver/KQML-Liver … Classification.pdf` | `d1701f6bba48046f37b43d1c4f17d3bf486a38b380ca3e1391d21128bba5448a` |
| `original/LICENSE_from_git_history_Apache-2.0` | `c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4` |
| `handoff/ORIGINAL_MASTER_PROMPT.pdf` | `d45f74c40e9d1d3cb54c479fee43d53c538aaf8ad3657363aea077a601e692d4` |

## 3. Dependencies & môi trường
- Gốc (notebook cell 2–4): numpy, scipy, pandas, scikit-learn 1.7.1, imbalanced-learn 0.14.1, torch 2.9.1, tensorflow 2.14.0, keras 2.14.0, autograd 1.8.0, pykan 0.2.8, pennylane 0.42.3, pennylane-lightning 0.42.0, matplotlib 3.10.8, seaborn 0.13.2, plotly 6.5.2, tqdm 4.67.2, joblib 1.5.3; Python 3.10.22 (Kaggle).
- Đã dựng: Python 3.11.18, torch 2.9.1+cpu, pykan 0.2.8, pennylane 0.42.3, pennylane-lightning 0.42.0, scikit-learn 1.7.1, numpy 2.2.6 → `env/requirements-pinned-py311.txt`. TensorFlow/keras/imbalanced-learn chưa cài (notebook không dùng trong luồng chính).
- Máy: 4 CPU, 15 GB RAM, không GPU.

## 4. Tình trạng toàn vẹn
- Notebook dùng đường dẫn Kaggle (`/kaggle/input/...`) và file `requirements.txt` không có trong repo → cần sửa đường dẫn khi script hoá (P2.1).
- Code tính feature importance / symbolic formula / interaction maps (Table 2, Fig. 5) **không có** trong repo hay notebook (PF-05).
- Code các baseline Table 1 **không có** (PF-07).

## 5. Blockers
- Không có quyền push `main` của repo đích → làm trên branch phát triển (D-001, Q-02).

## 6. Hệ thống quản lý tri thức
Đã tạo: `RESEARCH_STATE.md`, `AGENTS.md`, `docs/*`, registries (literature, RQ, gaps, ideas, hypotheses, theory, datasets, methods, experiments, findings, negative results, claims), `handoff/`. Quy ước ID: `docs/RESEARCH_KNOWLEDGE_MANAGEMENT.md`.
