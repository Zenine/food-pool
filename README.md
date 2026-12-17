# 食养选餐器（Food Pool）

按“主食 1 + 蛋白 1 + 蔬菜 1–2 + 做法模板”四步，搭出一顿少油、控量的家常减脂餐。食材与参考食谱来自国家卫生健康委员会《成人肥胖食养指南（2024年版）》。纯静态网页，手机电脑都能用，不用登录，不收集任何数据。

<p align="center">
  <img src="docs/images/screenshot-desktop.webp" alt="电脑端：四步选餐、组合分析与最终菜谱" width="640">
  &nbsp;
  <img src="docs/images/screenshot-mobile.webp" alt="手机端首页" width="220">
</p>

## 功能

- **四步选餐**：依次选主食、蛋白、蔬菜 / 高纤维、做法模板（6 种），右侧实时给出组合分析和餐盘份量（半盘蔬菜、四分之一盘蛋白、四分之一盘主食，用拳头、掌心估量）。
- **一键随机**：按当前时令随机配好一餐，不知道吃什么时点一下。
- **最终菜谱**：只用你选的食材生成执行卡，含工具、耗时、少油改法、2–4 步做法，以及家人加量的写法（同一锅菜，不必做两套饭）；顶部显示全部已选食材图，并配一张对应做法的示意图（只画炊具与做法，不画具体菜品）。
- **时令**：按日期自动判断季节，优先推荐当季食材，也可手动切换。
- **单一食材池**：共 100 种，大部分来自卫健委食谱——在 84 套食谱中出现 ≥5 套的食材入选，另保留少量原有常见食材（如西兰花、豆腐、核桃仁）；顶部搜索框可按名称过滤。调味品和油不列入食材池。
- **卫健委食谱**：指南附录 3 的全部 84 套食谱，按地区（东北、西北、华北、华东、华中、西南、华南）、季节和热量（1200/1400/1600 千卡）查看，标出每餐菜品、用量和油盐。
- 药食同源材料（共 32 种）不进入食材池和食谱显示。

## 使用

直接打开 `site/index.html`，或在线访问 GitHub Pages：<https://zenine.github.io/food-pool/>。

本地预览：

```bash
cd site && python3 -m http.server 8000
```

## 数据来源与生成

- 原文：国家卫生健康委员会《成人肥胖食养指南（2024年版）》附录 3（[PDF](https://www.nhc.gov.cn/wjw/c100378/202402/afd5dda4bd6745fda10aad8d43a16369/files/1732845128308_77058.pdf)）。PDF 不进仓库，下载与校验方法见 `data/nhc-2024/README.md`。
- `scripts/build_food_pool_nhc.py` 用 `pdftotext -bbox-layout`（poppler-utils）按表格几何切分餐次，结合 `data/nhc-2024/byc.json` 的食材分类，生成 `site/nhc-data.js`。同样输入得到同样字节，生成文件不要手改。
- 食材图与做法示意图均为统一风格生成的白底实物图，清单见 `site/assets/food/SOURCES.md` 与 `site/assets/methods/SOURCES.md`。

## 开发与验证

- `bash scripts/verify.sh`：先用 `scripts/check_contrast.py` 校验关键文字对比度（WCAG AA），再运行 pytest 测试（页面逻辑测试通过 Node.js 执行页面脚本，需要本机有 Node.js）。
- `python3 scripts/check_layout.py`：手动运行的版式检查（需要 Python Playwright 与 Chromium），在 320–1280px 六档宽度下查横向滚动、元素重叠和按钮折行；加 `--screenshots <目录>` 另存电脑与手机整页截图。
- 推送到 `main` 后，GitHub Actions 先跑测试，再把 `site/` 目录发布到 GitHub Pages。

## 说明

本项目只做日常配餐参考，不能替代医生或注册营养师的个体化建议。

## 许可证

代码与页面使用 [MIT](LICENSE)。食谱数据整理自上述国家卫健委公开文件，引用时请注明原始出处。
