# 《成人肥胖食养指南（2024年版）》源数据

- `byc.json`：食材分类（生成选餐器食材池用）。
- 原文 PDF 不入库，重跑 `scripts/build_food_pool_nhc.py` 前下载到 `dl/g.pdf`：

```bash
mkdir -p data/nhc-2024/dl
curl -L -o data/nhc-2024/dl/g.pdf https://www.nhc.gov.cn/wjw/c100378/202402/afd5dda4bd6745fda10aad8d43a16369/files/1732845128308_77058.pdf
sha256sum data/nhc-2024/dl/g.pdf  # ce7e43937883f2d89bb3b505a410d023df510027e2015457d2800e98f5a330a2
```
