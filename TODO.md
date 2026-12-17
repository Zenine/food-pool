# TODO

- 接入 23 张新食材图：单一食材池里 23 种卫健委食材仍显示叶片占位图。下一步：Codex 生图完成后，逐张压成 720px WebP（quality 82）放到 `site/assets/food/<id>.webp`，接入 `FOOD_IMAGE_URLS`，同步更新 `site/assets/food/SOURCES.md`。验证：探针统计无图食材数为 0，`bash scripts/verify.sh` 通过。
- 手机微信真机检查新版界面：美化后只在模拟浏览器截图核对过。下一步：微信打开线上地址，走一遍一键随机、手选四步、搜索、卫健委食谱切换。验证：无错位、无横向滚动、按钮可点。
