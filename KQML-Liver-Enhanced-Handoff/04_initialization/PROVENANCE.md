# Provenance checks — 2026-12-09
- GitHub connector get_repo: original public, main, pull/push true for connected account; do NOT use upstream write access. Destination API 404 (missing or permission issue, not definitive nonexistence). fetch_commit(main) returns c49b57f15581905b861d783fbd653cd25b57d366, title Delete IndianLiverPatientDataset(ILPD).csv. https://github.com/nhatlong113/KQML-Liver/commit/c49b57f15581905b861d783fbd653cd25b57d366. Both direct git ls-remote attempts failed DNS.
- https://arxiv.org/abs/2611.15241 public v1 2026-11-11; https://arxiv.org/pdf/2611.15241 public PDF 12 pages accessible via web, title page inspected; not yet reconciled in full (P1). Local curl failed DNS. README currently says ACIVS 2026 under review; actual submission/coauthor permissions to confirm. No claim of Q1 acceptance.
- UCI DS225 CC BY 4.0 verified, exact Kaggle variant unknown; do not restore deleted dataset without clarification.
- PDF master prompt extracted with pdftotext -layout: 35 pages; whitespace-normalized comparison with ORIGINAL_MASTER_PROMPT.md body exact match. Input manifest 44/44 matched.
- No remote writes or clones; local RKB only; no GPU quota committed.


User-supplied candidate DS-001 received 2026-12-09; SHA256 087742ae192b7391e194eba5b332cadbc230a7f847289a6a1684539a7905bac3; 23,811 bytes. Schema, row matching and historical split sizes verified, original byte identity and distribution rights unconfirmed.
