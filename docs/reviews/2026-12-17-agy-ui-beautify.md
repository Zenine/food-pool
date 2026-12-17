# AGY 界面美化建议（2026-12-17）

来源：Antigravity（gemini-4-neon-xhigh）读取 `site/index.html` 与 8 张截图（电脑 / 手机 × 初始、一键随机、搜索“鱼”、卫健委食谱）后给出的清单，只出建议不改文件。下方“核实”由 Claude 对照源码与截图逐条判定。

## 核实结论

| 条 | 优先级 | 主题 | 核实 | 处理建议 |
|---|---|---|---|---|
| 1 | 高 | 手机首屏压缩 | 属实：≤480px 下 h1 48px、时令 2 列 3 行、两按钮上下堆叠，首屏只见标题区 | 采纳 |
| 2 | 高 | 手机食材两列、图片不裁切 | 属实：≤480px 单列，主食一步约 4–5 屏 | 采纳 |
| 3 | 高 | 电脑主按钮折行、卫健委视图右侧空白 | 属实：截图中“一键随机生成一餐”折成两行 | 采纳 |
| 4 | 高 | 对比度与“为什么”被覆盖 | 属实：执行卡小字 4.04:1、暖底次要字 4.49:1；`.template-card p` 权重高于 `.template-match`，高亮被盖成灰色 | 采纳 |
| 5 | 高 | 手机步骤状态掉行、折叠提示 | 属实 | 采纳 |
| 6 | 高 | 绿色按钮分层、“自动”与“冬季”像双选 | 属实 | 采纳 |
| 7 | 高 | 热量按钮被拉宽、原文链接默认蓝 | 属实：`.nhc-source a` 无样式 | 采纳 |
| 8 | 高 | 焦点框、减少动效、点按反馈、热区 | 属实：全文无 `:focus-visible` 与 `prefers-reduced-motion` | 采纳 |
| 9 | 中 | 圆角分级、阴影减轻 | 部分属实，属风格取舍 | 采纳 |
| 10 | 中 | 餐盘三格分色、份量字去伪斜体 | 属实 | 采纳 |
| 11 | 中 | 组合分析去框、电脑侧栏可滚 | 属实 | 采纳 |
| 12 | 中 | 最终菜谱图片被拉长裁切 | 属实：电脑端三张食材图被拉成窄竖条 | 采纳 |
| 13 | 中 | 无图占位图降噪 | 属实；与“更多”层补图互补 | 采纳 |
| 14 | 中 | 调味与油像可点按钮 | 属实 | 采纳 |
| 15 | 中 | 搜索框间距、放大镜图标 | 属实 | 采纳 |
| 16 | 中 | 卫健委食谱双列与油盐提示卡 | 属实 | 采纳 |
| 17 | 低 | 标题改宋体、降字重 | 部分属实：字重过重属实；改宋体会改变品牌观感，本机预览无宋体无法确认效果 | 只降字重与放宽行高，不换宋体 |
| 18 | 低 | 选中勾选角标、标签降饱和 | 属实 | 采纳 |
| 19 | 低 | 进度条连线随完成点亮 | 属实 | 采纳 |
| 20 | 低 | 品牌标与时令状态胶囊 | 属实 | 采纳 |
| 21 | 低 | 页脚分隔、行宽、链接下划线 | 属实 | 采纳 |

## AGY 原文

### 当前视觉主要问题总结

当前page-index.html（page-index.html）的绿色米白食养基调方向明确、功能完整，但在视觉层级与信息密度上缺乏克制：全站大面板、内卡、按钮与分析条均采用同质化的 `1px` 灰框与 `8px` 圆角，形成“盒套盒”的线框感，且导航切换、时令选项与主行动按钮共用同一饱和度实心绿，导致首屏焦点分散。移动端微信可用性存在明显瓶颈：首屏 `.hero` 高度占满整屏、单列食材卡将第 1 步拉长至近 4–5 屏，折叠步骤的“未选/已选”状态换行掉底，且缺少触控反馈、足够热区、`prefers-reduced-motion` 与自定义 `:focus-visible` 焦点态。配色与排版细节上，`800/900` 过重字重与 `0.96` 紧缩标题行高让中文字形显得粘连，部分小字（如执行卡字段 `4.02:1`、暖底次要文字 `4.49:1`）未达 WCAG AA 对比度门槛，卫健委原文链接也遗漏了样式而呈原生纯蓝。桌面端和扩展数据场景还有几处明显版式失衡，包括主按钮折行、卫健委视图 Hero 右侧大块留白、热量筛选按钮被异常拉宽、最终菜谱左侧拼图被拉长裁切，以及无图食材重复展示高饱和占位 SVG。

---

### 美化建议清单（按优先级排序）

1. 〔高·移动端首屏压缩〕`.hero`、`h1`、`.lead`、`.season-options`、`.button-row`（page-index.html（page-index.html）、L984-L999（page-index.html））——现状问题：mobile-1-initial.png（mobile-1-initial.png） 与 mobile-2-random.png（mobile-2-random.png） 中 `.hero` 高度几乎占满整屏，下方视图切换和配餐流程被推出首屏；主因是移动端 `h1` 高达 `48px`、`.season-options` 拆成 2 列 3 行、`.button-row` 拆成单列两行堆叠——具体改法：`@media (max-width: 720px)` 下将 `.hero` 内边距收紧至 `14px 14px 12px`、`gap: 10px`；`h1` 调至 `34px`、`line-height: 1.12`；`.lead` 调至 `13.5px`、`line-height: 1.55`；`.season-options` 恢复 `grid-template-columns: repeat(3, minmax(0, 1fr))`（2 行排完 6 项，`gap: 6px`）；`.button-row` 改为 `grid-template-columns: minmax(0, 1.55fr) minmax(0, 1fr)` 单行并排（主按钮与清空按钮同行）——预期效果：移动端 `.hero` 高度减少约 140–170px，微信打开首屏即可露出视图切换与四步进度条，降低首屏压迫感。

2. 〔高·移动端双列食材网格与图幅防裁切〕`.food-grid`、`.food-card`、`.food-card img`（page-index.html（page-index.html）、L1001-L1015（page-index.html））——现状问题：mobile-1-initial.png（mobile-1-initial.png） 中 `@media (max-width: 480px)` 强制单列，第 1 步 21 个常用主食形成约 2800px 长的竖列，需连续滑 4–5 屏；且横排卡 `104px` 宽配 `object-fit: cover` 裁切了红薯、山药、荞麦面的两端——具体改法：将单列退化断点收缩至 `@media (max-width: 340px)`，在 `341px–719px` 采用 `grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px;`；`.food-card` 保持竖排 `grid-template-rows: 92px 1fr; border-radius: 12px;`；`.food-card img`（含桌面端）改用 `height: 92px`（桌面 `118px`）、`object-fit: contain; padding: 8px; background: #f6f8f3; mix-blend-mode: multiply; border-bottom: 1px solid #ecf0e8;`；`.food-card-body` 设 `padding: 8px 9px 10px; gap: 5px;` 且完整保留说明与季节文案——预期效果：移动端选餐纵向滚动长度缩短约 40%，单屏可见 4–6 张食材卡，白底实拍图融入浅绿灰画布且主体不再被裁切。

3. 〔高·桌面端主按钮防折行与卫健委视图 Hero 留白修复〕`.hero`、`.button-row`、`.shell[data-view="nhc"] .hero`（page-index.html（page-index.html）、L832-L836（page-index.html）、L1042（page-index.html））——现状问题：desktop-1-initial.png（desktop-1-initial.png） 与 desktop-2-random.png（desktop-2-random.png） 中 `.hero` 右栏宽仅 `300px` 且 `.button-row` 均分两列，导致“一键随机生成一餐”折成孤字“一餐”；desktop-4-nhc.png（desktop-4-nhc.png） 隐藏 `.hero-actions` 后 `.hero` 仍保持两列网格，右侧留下大块空白——具体改法：桌面端 `.hero` 改为 `grid-template-columns: minmax(0, 1fr) 348px; align-items: center; gap: 20px;`；`.button-row` 改为 `grid-template-columns: minmax(0, 1.65fr) minmax(0, 1fr);` 并为按钮加 `white-space: nowrap;`；新增 `.shell[data-view="nhc"] .hero { grid-template-columns: 1fr; padding: 18px 24px; }` 并限制 `.lead { max-width: 64ch; }`——预期效果：主按钮单行饱满呈现，切换卫健委食谱后顶部结构对称紧实，消除空洞感。

4. 〔高·WCAG AA 对比度修复与模板提示优先级缺陷〕`:root`（`--muted`）、`.execution-item span`、`.source-note`、`.food-search input::placeholder`、`.template-card .template-match`（page-index.html（page-index.html）、L727-L733（page-index.html）、L781-L794（page-index.html）、L810-L815（page-index.html））——现状问题：`.execution-item span`（`rgba(58, 70, 56, 0.7)` 叠在 `#f1f5ec` 上）实测对比度仅 `4.02:1`，`--muted: #647067` 落在 `.hero` 暖底 `#f8eed8` 上（`.season-head`）仅 `4.49:1`，均未达 WCAG AA 小字 `4.5:1` 标准；且 L788 `.template-card p` 选择器权重高于 L781 `.template-match`，将“为什么”高亮文字覆盖成灰色；搜索框 placeholder 未显式定色——具体改法：将 `--muted` 加深为 `#536056`（在 `#f8eed8` 达 `5.74:1`、在 `#f5f3ec` 达 `5.96:1`、在 `#ffffff` 达 `6.61:1`）；`.execution-item span` 改为 `color: #4e5b52; font-size: 12px; font-weight: 600;`（`6.46:1`）；`.source-note` 设为 `color: #4f5951;`（`6.57:1`）；`.food-search input::placeholder` 设为 `#5b675e`（`5.92:1`）；将 `.template-match` 改写为 `.template-card .template-match { color: #204b39; background: #e8f2eb; border-left: 3px solid #2f6f4f; padding: 8px 10px; }`（`8.38:1`）——预期效果：所有小字标签、执行卡字段和模板推荐理由稳定满足 WCAG AA，户外强光与长辈手机阅读均清晰易辨。

5. 〔高·移动端步骤状态归位与手风琴可折叠提示〕`.step-toggle`、`.step-state`、`.choice-step.is-open`、`.choice-step.is-complete`（page-index.html（page-index.html）、L936-L942（page-index.html））——现状问题：mobile-1-initial.png（mobile-1-initial.png） 与 mobile-2-random.png（mobile-2-random.png） 中，L936-L942 将移动端 `.step-toggle` 压为两列并把 `.step-state` 挤到第三行，5 个折叠步骤平白多占约 110px 高度；且“未选”与“已选”均为同色 `#204b39`，也无展开/折叠箭头提示——具体改法：移动端维持 `grid-template-columns: auto minmax(0, 1fr) auto; align-items: center; gap: 10px;` 并删去 `.step-state { grid-column: 2; }`；将 `.step-state` 改为右侧胶囊徽章：`padding: 3px 9px; border-radius: 999px; font-size: 12px; font-weight: 600; background: #eef1eb; color: #536056;`（未选态），`.choice-step.is-complete .step-state` 改为 `background: #e2efe6; color: #204b39;`（已选态）；`.choice-step.is-open .step-toggle` 设 `background: #f4f8f2;`，并借助 `.step-state::after` 或右侧 `7px` CSS 边框箭头指示展开（`rotate(180deg)`）——预期效果：移动端折叠步骤高度紧实、左右对齐，完成状态与可展开交互一眼可懂。

6. 〔高·绿色按钮层级分化、分段切换器与双选歧义消除〕`.view-switch`、`.quick-random-card`、`.primary-button`、`.season-option.is-current-season`（page-index.html（page-index.html）、L1017-L1036（page-index.html））——现状问题：mobile-1-initial.png（mobile-1-initial.png） 上半屏同时出现“自动”“一键随机生成一餐”“配餐选餐”三个同等体量的 `#2f6f4f` 实心绿块互相抢戏；`.quick-random-card` 绿橙渐变叠在暖米底上发灰；desktop-1-initial.png（desktop-1-initial.png） 中“自动”实心绿与“冬季”深绿框外发光同时高亮，极易误判为双选——具体改法：`.view-switch` 改造成一体式浅灰绿分段控制器：`background: #e6ece2; padding: 4px; border-radius: 12px; gap: 4px; border: 1px solid #d7e0d2;`，未激活项透明底 `#4d5a50`，激活项 `background: #ffffff; color: #204b39; border: 0; border-radius: 9px; box-shadow: 0 2px 6px rgba(32, 75, 57, 0.10);`；`.quick-random-card` 改净白半透底 `background: rgba(255, 255, 255, 0.80); border: 1px solid rgba(47, 111, 79, 0.20); border-radius: 12px; padding: 10px 12px;`；`.primary-button` 设为唯一主绿 `#286446`（白字 `7.00:1`）配 `box-shadow: 0 4px 12px rgba(40, 100, 70, 0.22)`；`.season-option.is-current-season:not([aria-pressed="true"])` 取消绿底和外环，改为 `background: #fffdf9; border: 1px dashed #7a9c86;` 并用 `::after` 添一个 `5px` `#2f6f4f` 小圆点标识当季——预期效果：导航、筛选与主操作建立清晰三级视觉权重，彻底消除“同时选中自动和冬季”的困惑。

7. 〔高·卫健委食谱筛选栏比例失调与原生蓝链修复〕`.nhc-filters`、`.nhc-options`、`.nhc-options[data-role="nhc-kcal"]`、`.nhc-source a`（page-index.html（page-index.html）、L1146-L1151（page-index.html））——现状问题：desktop-4-nhc.png（desktop-4-nhc.png） 中热量三按钮被 `repeat(3, minmax(0, 1fr))` 拉伸至每条约 `365px` 宽，与上方 `72px` 地区/季节按钮比例割裂；desktop-4-nhc.png（desktop-4-nhc.png） 与 mobile-4-nhc.png（mobile-4-nhc.png） 底部“查看原文 PDF”漏配样式，裸显浏览器默认 `#0000EE` 蓝字——具体改法：`.nhc-options` 改为 `display: flex; flex-wrap: wrap; gap: 8px;`，按钮设 `min-height: 40px; padding: 0 14px; min-width: 68px;`；`@media (min-width: 720px)` 下 `.nhc-options[data-role="nhc-kcal"]` 改为 `display: grid; grid-template-columns: repeat(3, minmax(96px, 118px)); width: fit-content;`，并将“季节”和“热量”归入同一双列行（`gap: 12px 28px`）；补充 `.nhc-source a { color: #204b39; font-weight: 700; text-decoration: underline; text-underline-offset: 3px; text-decoration-color: rgba(32, 75, 57, 0.45); }`——预期效果：筛选栏节奏克制规整，桌面端省去多余垂直空间，原文链接与全站食养视觉一致。

8. 〔高·微信触控热区、焦点环与减动效无障碍补齐〕`.season-option`、`.more-foods > summary`、全站 `:focus-visible`、`:active`、`@media (hover: hover)`、`@media (prefers-reduced-motion: reduce)`、`.app`（page-index.html（page-index.html）、L184-L193（page-index.html）、L429-L434（page-index.html））——现状问题：全站缺失 `:focus-visible` 规则，desktop-3-search.png（desktop-3-search.png） 搜索框聚焦弹出粗黑默认边框；全站未兼容 `prefers-reduced-motion`；`.more-foods > summary` 高仅 `24px`、`.season-option` 仅 `36px`，触控热区偏小；缺少微信 WebView 点击反馈与全面屏底边安全区——具体改法：统一设置 `:is(button, a, input, summary):focus-visible { outline: 2px solid #286446; outline-offset: 2px; }`；所有可点元素加 `touch-action: manipulation; -webkit-tap-highlight-color: transparent;` 及 `:active` 轻按反馈（如 `.primary-button:active { background: #1d4d35; transform: scale(0.985); }`），并将 `:hover` 包裹进 `@media (hover: hover) and (pointer: fine)`；移动端 `.season-option` 提至 `min-height: 40px`，`.more-foods > summary` 提至 `min-height: 44px; padding: 10px 14px; background: #f2f6ee; border: 1px solid #d9dfd2; border-radius: 10px; color: #204b39;`；`.app` 底部加 `padding-bottom: calc(16px + env(safe-area-inset-bottom));`；样式末尾补 `@media (prefers-reduced-motion: reduce) { *, *::before, *::after { transition-duration: 0.01ms !important; animation-duration: 0.01ms !important; scroll-behavior: auto !important; } .food-card[aria-pressed="true"], button:active { transform: none !important; } }`——预期效果：手机微信单手点击顺畅无灰块闪烁、全面屏底部不遮挡，键盘访问与减动效用户获得一致良好的体验。

9. 〔中·圆角梯度、柔和双层阴影与通透背景层级〕`:root`、`body`、`.hero`、`.workspace`、`.result-panel`、`.recipe-catalog`、`.nhc-view`（page-index.html（page-index.html）、L410（page-index.html））——现状问题：全站外层容器到微元素几乎清一色 `8px` 圆角（唯有搜索框突兀用 `12px`）；L37 `body` 几乎不透明的线性渐变盖住了底下两层径向光晕；desktop-1-initial.png（desktop-1-initial.png） 中 `--shadow: 0 14px 36px rgba(35, 50, 40, 0.12)` 投影过重，卡片边缘显脏——具体改法：建立三级圆角变量 `--radius-lg: 16px`（主模块面板）、`--radius-md: 12px`（食材/菜谱/步骤卡、搜索框、主按钮）、`--radius-sm: 8px`（小筛选项、执行卡格子、品牌标）；`body` 底色精修为清爽米灰绿 `#f3f5ef`，将两层径向柔光调至最上层（透明度降为 `0.10` 与 `0.08`）；主卡片改用轻盈双层阴影 `0 1px 2px rgba(26, 42, 32, 0.04), 0 8px 22px rgba(26, 42, 32, 0.055)`，移动端减为 `0 1px 2px rgba(26, 42, 32, 0.04), 0 4px 12px rgba(26, 42, 32, 0.05)`——预期效果：画面从“厚重线框卡片”升级为轻盈温润的自然食养卡片体系。

10. 〔中·减脂餐盘 211 色彩区分与信息主次纠偏〕`.plate`、`.plate-box`、`.plate-portion`、`.plate-box span`（page-index.html（page-index.html））——现状问题：desktop-2-random.png（desktop-2-random.png） 与 mobile-2-random.png（mobile-2-random.png） 中，三块餐盘同色无区分；静态份量说明 `.plate-portion` 因用 `<em>` 变成生硬的中文伪斜体黑字，反而压过了浅灰色的已选食材（`.plate-box span`），主次倒置——具体改法：`.plate-portion` 设 `font-style: normal; font-size: 12px; font-weight: 500; color: #536056;`；`.plate-box span` 提升为 `color: #1f2620; font-size: 15px; font-weight: 700; margin-top: 2px;`；三格各配 `3px` 语义色左边框与微浅底——蔬菜（`:nth-child(1)`）`border-left: 3px solid #2f6f4f; background: #f1f7f2;`、蛋白（`:nth-child(2)`）`border-left: 3px solid #285d70; background: #f0f6f8;`、主食（`:nth-child(3)`）`border-left: 3px solid #b07328; background: #faf6ee;`，`padding: 10px 12px; border-radius: 10px;`——预期效果：半盘菜/四分之一蛋白/四分之一主食结构一秒扫清，已选内容突出、份量提示清晰且不再有锯齿伪斜体。

11. 〔中·组合分析去“9 框堆叠”与桌面粘性侧栏防溢出〕`.result-panel`、`.analysis-list`、`.analysis-list li`（page-index.html（page-index.html）、L910-L913（page-index.html））——现状问题：desktop-2-random.png（desktop-2-random.png） 与 mobile-2-random.png（mobile-2-random.png） 中 9 条分析每条包一个描边白框，视觉噪点高；桌面端右侧粘性栏总高约 1100px，超出常规笔记本视口导致下方要点不便随屏查看——具体改法：将 `.analysis-list` 改为统一清单卡：`background: #f9fbf7; border: 1px solid #dfe5da; border-radius: 12px; padding: 4px 12px; gap: 0;`；`.analysis-list li` 去掉各自外框，改用底部分割细线 `border: 0; border-bottom: 1px solid #e9eee4; background: transparent; padding: 8px 0 8px 14px; font-size: 13px; line-height: 1.55; position: relative;`（末项 `border-bottom: 0;`）并配 `5px` `#2f6f4f` 左侧圆点 `::before`；桌面端 `.result-panel` 增设 `max-height: calc(100vh - 36px); overflow-y: auto; scrollbar-gutter: stable;`——预期效果：组合分析视觉大幅清爽、垂直高度减少约 25%，桌面端滚动选餐时可顺畅浏览完整分析。

12. 〔中·最终菜谱图片构图重构与厨房步骤高亮〕`.recipe-card`、`.recipe-combo-image`、`.recipe-body`、`.recipe-block`、`.recipe-card ol`、`.score`（page-index.html（page-index.html）、L873-L879（page-index.html））——现状问题：desktop-2-random.png（desktop-2-random.png） 中桌面端 `.recipe-combo-image` 随右侧正文纵向拉升至约 720px，虾、西兰花、生菜三张图变成窄竖条被严重裁切；下方五个 `.recipe-block` 仅以 `9px` 间距平铺，做菜步骤缺乏层次；“已生成”徽章用蓝色与卫健委标签语义混淆——具体改法：桌面端与移动端统一将 `.recipe-card` 设为上下布局（`grid-template-columns: 1fr`），顶部 `.recipe-combo-image` 为三等分横条（`grid-template-columns: repeat(3, minmax(0, 1fr)); height: 128px;`，移动端 `96px`），图片用 `object-fit: contain; padding: 8px; background: #f6f8f3; mix-blend-mode: multiply;`；`.recipe-body` 设 `padding: 16px; gap: 12px;`，各 `.recipe-block` 加顶部虚线 `border-top: 1px dashed #e5ebe0; padding-top: 10px;`；`.recipe-card ol` 改为自定义 `20px` 圆形绿底数字徽章（`#e4f1e8` / `#204b39`）并把步骤正文设为 `font-size: 14px; color: #222923; line-height: 1.65;`；`.score` 改语义绿 `background: #e4f1e8; color: #204b39;`——预期效果：食材组合图完整清晰，做饭时瞄一眼手机就能快速定位“执行卡”与“2-4 步做法”。

13. 〔中·无图占位 SVG 降噪与扩展食材卡轻量呈现〕`fallbackImage`、`.more-foods .food-card`（page-index.html（page-index.html）、L1415-L1423（page-index.html））——现状问题：desktop-3-search.png（desktop-3-search.png） 与 mobile-3-search.png（mobile-3-search.png） 搜索“鱼”时，14 个卫健委扩展食材全部重复显示高饱和黄绿蓝三圆 `"Food Pool"` 占位图，视觉反复轰炸、观感廉价——具体改法：将 `fallbackImage` SVG 重绘为低饱和单色叶片/餐盘简笔徽标（底色 `#f2f6ee`、线条 `#bccbb8`、底部小字 `#637568` `14px`）；同时为 `.more-foods .food-card` 缩减图区高度（桌面 `grid-template-rows: 72px 1fr`、移动端双列 `grid-template-rows: 60px 1fr`），把视觉空间让给食材名与标签——预期效果：展开几十种卫健委扩展食材或搜索结果时界面整洁柔和，不再像大片图片裂图。

14. 〔中·“调味与油”降噪以避免误判为交互按钮〕`.seasoning-list`、`.seasoning-list h3`、`.seasoning-chips span`（page-index.html（page-index.html））——现状问题：desktop-2-random.png（desktop-2-random.png） 与 mobile-2-random.png（mobile-2-random.png） 中“调味与油（仅展示，不参与组合）”视觉占地比已完成的前四步总和还高，19 个带实线边框的 `13px` 药丸外观近似可点筛选标签，易引发误点击——具体改法：保持全部条目与来源文字不变，将 `.seasoning-list` 弱化为安静参考块：`background: #fafbf8; border: 1px dashed #d4dcd0; border-radius: 12px; padding: 10px 12px;`；标题 `.seasoning-list h3` 改为 `font-size: 13px; color: #536056; font-weight: 700;`；`.seasoning-chips` 设 `gap: 5px;`，项内 `span` 改为无边框静态微标签：`border: 0; border-radius: 6px; background: #eef2ea; color: #4d5950; padding: 3px 8px; font-size: 12px; line-height: 1.4;`——预期效果：清晰传达“只读展示”属性，降低视觉噪音，让注意力聚焦到选餐步骤与最终菜谱。

15. 〔中·搜索框间距收口与内联图标增强〕`.food-search`、`.food-search input`、`.food-search-hint`（page-index.html（page-index.html））——现状问题：desktop-1-initial.png（desktop-1-initial.png） 中 `.food-search` 的 `margin-bottom: 12px` 与 `.main-column` 的 `gap: 14px` 及空 `.food-search-hint` 的 `margin-top: 6px` 叠加，在搜索栏与工作区间留出过宽断层；且输入框无搜索符号，辨识偏弱——具体改法：移除 `.food-search` 底部外边距（`margin: 0`）；增补 `.food-search-hint:empty { display: none; }`，有内容时设为柔和提示条（`margin-top: 8px; padding: 6px 10px; border-radius: 8px; background: #ebf3e8; color: #204b39; font-size: 12.5px;`）；`.food-search input` 左侧内嵌 data-URI 细线放大镜 SVG（`padding: 10px 14px 10px 40px; border: 1px solid #cbd5c6; border-radius: 12px;`），聚焦态设 `border-color: #286446; box-shadow: 0 0 0 3px rgba(40, 100, 70, 0.14);`——预期效果：搜索框与下方食材区衔接紧密，搜索入口与命中数量反馈清晰精致。

16. 〔中·卫健委一日食谱双列菜品与油盐高亮栏〕`.nhc-card`、`.nhc-meal`、`.nhc-meal-title`、`.nhc-dishes`、`.nhc-oil`（page-index.html（page-index.html））——现状问题：desktop-4-nhc.png（desktop-4-nhc.png） 中宽屏卡片里菜品单列纵排，右侧超 70% 留白；mobile-4-nhc.png（mobile-4-nhc.png） 中三餐标题无胶囊容器，底部“全天植物油20g，盐<5g”仅为普通加粗黑字，核心控量信息不够醒目——具体改法：`.nhc-meal-title` 改为餐次胶囊：`display: inline-flex; justify-content: center; align-self: start; background: #eaf2ec; color: #204b39; font-size: 13px; font-weight: 700; padding: 4px 10px; border-radius: 999px;`；`@media (min-width: 720px)` 下 `.nhc-meal` 左栏扩至 `74px`，`.nhc-dishes` 改为 `grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px 28px;`；`.nhc-oil` 改为底栏提示卡：`background: #f3f8f1; border: 1px solid #d4e3d0; border-radius: 10px; padding: 10px 14px; color: #204b39; font-size: 14px; font-weight: 700;`——预期效果：桌面端食谱饱满均衡、移动端餐次清晰分段，全天油盐限额一目了然。

17. 〔低·中文字体字重降噪与主标题呼吸感精修〕`:root`、`h1`、`.chip`、`.recipe-label`（page-index.html（page-index.html）、L126-L132（page-index.html）、L495-L507（page-index.html））——现状问题：全站大量 `11px–13px` 小字使用 `font-weight: 800`，`h1` 使用 `font-weight: 900` 且 `line-height: 0.96`，在 desktop-1-initial.png（desktop-1-initial.png） 与 mobile-1-initial.png（mobile-1-initial.png） 中大标题上下行几乎相碰、小字在安卓与低分屏上易糊笔——具体改法：不引入外部字体，`h1` 字体栈改为 `"Noto Serif CJK SC", "Songti SC", "STSong", "PingFang SC", serif`，字重降为 `700`、`line-height: 1.14`、桌面字号微调至 `52px`；全局加 `-webkit-font-smoothing: antialiased;`；`.chip`、`.recipe-label`、`.nhc-filter-label`、`.progress-step` 等小字统一降字重至 `600`，`.chip` 字号微调至 `11.5px`、`padding: 2px 8px`——预期效果：中文字形清朗透气，标题更具东方食养杂志的克制美感。

18. 〔低·食材选中勾选角标与三类标签色阶收敛〕`.food-card[aria-pressed="true"]`、`.chip.seasonal`、`.chip.source`（page-index.html（page-index.html）、L519-L522（page-index.html）、L1153-L1156（page-index.html））——现状问题：食材卡选中时仅靠外圈绿边，缺少勾选图形标记；desktop-1-initial.png（desktop-1-initial.png） 中“主食杂豆 + 时令 + 卫健委指南 2024”三块实底色在窄卡上略显杂乱——具体改法：为 `.food-card` 设 `position: relative;`，选中态增设 `background: #f2f8f4; border-color: #286446;` 并在右上角 `top: 8px; right: 8px;` 用 `::after` 渲染 `22px` 圆形白勾徽标（`background: #286446; color: #fff; font-size: 12px;`）；`.chip.seasonal` 调柔为 `background: #fcf1cc; color: #684c0b;`，`.chip.source` 改为轻描边次级标 `background: #f3f7f8; border: 1px solid #d0dfe4; color: #285d70;`——预期效果：已选食材一眼锁定（对色弱用户也友好），标签色阶干净不花哨。

19. 〔低·四步进度条连接线联动与独立底座〕`.meal-progress`、`.progress-step`、`.progress-step:not(:last-child)::after`（page-index.html（page-index.html））——现状问题：desktop-2-random.png（desktop-2-random.png） 与 mobile-2-random.png（mobile-2-random.png） 中四步全部完成变绿，但连接线依旧为 `1px` 淡灰未点亮；且进度条直接裸露在背景上，点击跳转感弱——具体改法：为 `.meal-progress` 添加轻承托底条：`background: rgba(255, 253, 249, 0.85); border: 1px solid #e0e6db; border-radius: 12px; padding: 10px 8px;`；连接线加粗至 `height: 2px; top: 17px;`，并增加 `.progress-step.is-complete:not(:last-child)::after { background: #2f6f4f; }`；步骤项微调 `border-radius: 8px; padding: 4px 2px;` 并在桌面悬停时显示浅绿底——预期效果：进度连线随完成状态贯通点亮，步骤条具备明确的快捷导航感。

20. 〔低·品牌印记与时令状态胶囊形态区分〕`.brand-lockup`、`.brand-mark`、`.season-current`（page-index.html（page-index.html）、L169-L176（page-index.html））——现状问题：desktop-1-initial.png（desktop-1-initial.png） 中 `.brand-lockup` 英文无字距显得紧促；`.season-current`（“自动 · 当前 冬季”）与下方可点 `.season-option` 同样为 `8px` 方角带框，容易让人误以为也能点击——具体改法：`.brand-lockup` 设 `letter-spacing: 0.04em; font-weight: 700;`，`.brand-mark` 改用柔和渐变 `background: linear-gradient(135deg, #2f6f4f, #204b39); border-radius: 9px; box-shadow: 0 3px 8px rgba(32, 75, 57, 0.22);`；`.season-current` 改为无框全圆角信息胶囊：`border: 0; border-radius: 999px; background: rgba(47, 111, 79, 0.10); padding: 3px 10px; font-size: 12px;`——预期效果：品牌徽标更具手作食养质感，静态状态提示与下方操作按钮形态一目了然。

21. 〔低·页脚免责声明与数据来源版式收口〕`.source-note`、`.source-note a`（page-index.html（page-index.html））——现状问题：desktop-1-initial.png（desktop-1-initial.png） 至 desktop-4-nhc.png（desktop-4-nhc.png） 底部两段说明无顶部分隔且单行横跨 `1180px`（超 95 字/行）；开源链接默认无下划线，移动端缺少可点击提示——具体改法：完整保留全部文案，为首段 `.source-note` 加 `border-top: 1px solid #dde3d7; margin-top: 6px; padding-top: 14px;`，统一设为 `font-size: 12.5px; line-height: 1.7; color: #4f5951; max-width: 82ch;`；`.source-note a` 默认展示柔和下划线 `text-decoration: underline; text-underline-offset: 3px; text-decoration-color: rgba(32, 75, 57, 0.40); font-weight: 700;`——预期效果：页脚食物交换份、指南出处与免责声明既完整权威又舒适耐读，手机端一眼识出可点击链接。

## 处理结果（2026-12-17）

1. ≤720px：hero 内边距 14/14/12、h1 34px、导语 13.5px、时令 3 列 2 行、两按钮同行（1.55fr / 1fr）。
2. 食材网格 341px 以上两列、≤340px 单列；卡片竖排，图 92px（≥720px 为 118px），`object-fit: contain` 加浅底与 multiply 混合。
3. ≥860px hero 两栏改为 `1fr 348px`、居中对齐；按钮行 1.65fr / 1fr 且不折行；卫健委视图 hero 改单栏；导语限 64ch。
4. `--muted` 改 #536056，执行卡字段、页脚、placeholder 按建议定色；`.template-card .template-match` 提高权重并改左边框高亮；新增 `scripts/check_contrast.py` 校验 14 组色对。
5. 手机端步骤头保持三列，状态改右侧胶囊（未选灰、已选绿）带展开箭头，展开态加浅绿底。
6. 视图切换改分段控件；快捷配餐卡改白底；主按钮唯一实心绿 #286446 带阴影；当季按钮改虚线框加小圆点，已选时令改浅绿底。
7. 卫健委筛选按钮改自动宽度；≥720px 季节与热量同行、热量列宽 96–118px；手机端热量三等分；原文链接补站内绿与下划线。
8. 新增统一 `:focus-visible`、点按反馈、去点击高亮、hover 只在精确指针生效、`prefers-reduced-motion` 关闭动效；时令按钮 40px、“更多”入口 44px；底部留安全区。
9. 圆角分 16/12/8 三级；页面底改 #f3f5ef、光晕降到 0.10/0.08；阴影改轻双层，手机端更轻。
10. 餐盘三格加绿 / 蓝 / 橙左边框与浅底；份量提示去斜体降为次要色，已选食材加粗放大。
11. 组合分析合成一张清单卡，条目用分割线与圆点；桌面侧栏保持 sticky 并加 `max-height` 与内部滚动。
12. 最终菜谱一律上图下文，三图横排 128px（手机 96px）不裁切；正文块加虚线分隔，做法步骤改圆形序号；“已生成”改绿色。
13. 无图占位改低饱和叶片线稿；“更多”层卡片图区缩到 72px（手机 60px）。
14. 调味与油改虚线浅底参考块，标签去边框、缩小、弱化颜色。
15. 搜索框去底部外边距、加放大镜图标与聚焦环；提示条为空时隐藏，有内容时显示浅绿条。
16. 餐次标题改胶囊；≥720px 菜品两列、餐次栏 74px；全天油盐改浅绿提示卡。
17. 只降字重（全页去掉 800/900，h1 700、小字 600）、h1 行高 1.14、全局 antialiased；未换字体。
18. 选中食材卡加右上角白勾圆标与浅绿底；时令标签降饱和，卫健委标签改浅底描边。
19. 进度条加浅底承托，连线加粗到 2px 并随完成变绿，桌面悬停显示浅绿底。
20. 品牌字加 0.04em 字距、品牌标改渐变带阴影；“自动 · 当前”改无框胶囊。
21. 页脚首段加顶部分隔线，字号 12.5px、行高 1.7、限 82ch；页脚链接默认带下划线。

新增 `scripts/check_layout.py`（Playwright，手动运行）检查 320–1280 六档宽度下无横向滚动、可点元素不重叠、按钮文字不溢出等；与现有测试无冲突（`.result-panel` 保持 sticky）。
