# AGY 文字与视觉审阅（第二轮，2026-12-17）

来源：Antigravity（gemini-4-neon-xhigh）读取 `site/index.html`、README 与 8 张截图，只出清单。下表为 Claude 对照源码核实后的结论与处理口径；“按口径”指实施时以本表为准，与 AGY 原文不同之处以本表为准。

## 文字部分核实

| 条 | 类 | 核实 | 处理口径 |
|---|---|---|---|
| 1 | A | 属实：膳食指南坚果约 50–70g/周，“1 小把/周或 10–15g”混淆频率与单次量 | 统一为“坚果约 10g/天（2–3 个核桃仁）” |
| 2 | A | 属实：250g 未写“每餐”“生重” | 采纳 |
| 3 | A | 部分属实：每周 1 次属个人计划口径，公开版无依据；牛肉全年供应 | 去掉频率限制，季节改四季 |
| 4 | A | 属实 | 采纳（莴笋改春秋，其余列出项改四季，鸭肉文案按建议） |
| 5 | A | 属实：生成“清蒸茄子少油”病句 | 采纳 |
| 6 | A | 属实 | 采纳，id 不变 |
| 7–9 | A | 属实 | 采纳 |
| 10 | A | 属实：食物交换份不分“优先/可用” | 去掉相关字样 |
| 11 | A | 部分属实：蔬菜用橙色“中”级标签易误读 | 蔬菜类标签不用橙色降级样式；不改分类体系 |
| 12 | A | 属实 | 采纳（山药、红薯、紫薯补入不叠米饭提示；鸡蛋按个计） |
| 13 | A | 属实 | 采纳 |
| 14 | A | 属实 | 采纳 |
| 15 | A | 属实：页面称已去掉药食同源材料，但大枣、山药等仍在 | 改为“已略去 32 种偏药膳的药食同源材料，大枣、山药等常见食材按原食谱保留”；README 同步 |
| 16–20 | B | 属实 | 采纳 |
| 21–24 | C | 属实 | 采纳；主食统一“午餐约 1 拳、晚餐约半拳” |
| 25 | C | 属实：名为“蒸后拌”，步骤却是煎焖 | 不改名（做法示意图是蒸笼加拌碗）；改步骤使蛋白也蒸熟后拌，工具改“蒸锅 + 拌碗” |
| 26–30 | C | 属实 | 采纳；热量单位改“千卡” |
| 31–35 | D | 属实 | 采纳；免责句“不能替代营养师建议”保留 |
| 36 | D | 属实 | 采纳；“蔬菜 / 高纤维”改“蔬菜 / 菌藻”（含海带紫菜） |
| 37 | D | 属实 | 采纳 |

## 视觉部分核实

| 条 | 优先级 | 核实 | 处理 |
|---|---|---|---|
| 1 | 高 | 属实：侧栏末条被截断无滚动提示 | 采纳 |
| 2 | 高 | 属实 | 采纳 |
| 3 | 高 | 属实 | 采纳 |
| 4 | 高 | 属实 | 采纳 |
| 5 | 中 | 属实 | 采纳 |
| 6–7 | 中 | 属实 | 采纳 |
| 8 | 中 | 属实：字体栈含 SimSun | 去掉 SimSun、缩小桌面字号；保留现有衬线标题风格 |
| 9–12 | 中/低 | 属实 | 采纳 |

## AGY 原文

以下为基于 page-index.html（page-index.html）、README.md（README.md） 及 8 张桌面/手机截图的审阅问题清单（未修改任何文件，保留页脚“只做日常执行参考，不能替代营养师建议”免责声明，不涉及 `nhc-data.js` 内部数据）。

---

### 第一部分：文字审阅（页面可见文案 + README）

#### A. 常识性 / 营养学事实错误或不准确

1. 〔类别 A〕`FOODS.snacks`（`id: "walnut"`，page-index.html（page-index.html））原文 `priority: "坚果 1 小把 / 周"`、`note: "脂肪密度高；按 1 小把 / 周或 10-15g 控量，不随手抓。"`，以及 `.source-note`（L1695（page-index.html））与 `buildAnalysis`（L2342（page-index.html））的`"核桃仁按 1 小把 / 周或 10-15g 控量"`——《中国居民膳食指南》建议坚果每周 50–70g（折合每天约 10g），减脂期 10–15g（约 2–3 个核桃仁）是**单日/单次**控量而非“每周 1 小把”（每周仅 10–15g 合每天不到四分之一颗核桃），且把每周频率与单次重量用“或”并列，概念混淆——建议改成：`priority: "坚果约 10g / 天"`、`note: "油脂含量高，每天 2–3 个核桃仁（约 10–15g，一小把）即可。"`；`buildAnalysis` 与页脚同步改为`"核桃仁每次约 10–15g（2–3 个），每周合计不超过 50–70g。"`。

2. 〔类别 A〕`.plate-box` `.plate-portion`（page-index.html（page-index.html））原文 `"约 2 个拳头；中晚餐约 250g"`——《成人肥胖食养指南》建议全天蔬菜不少于 500g（生重），即午晚**每餐**约 250g；原文漏掉“各”字（下一格写了“午晚各一掌”），极易被误读为两餐一共只吃 250g，且未注明“生重”（叶菜熟后缩水明显）——建议改成：`"每餐约 2 拳（生重约 250g），午晚各一份"`。

3. 〔类别 A〕`FOODS.proteins`（`id: "lean-beef"`，page-index.html（page-index.html））原文 `seasonal: ["autumn", "winter"]`、`note: "食物交换份可用蛋白；频率控制在每周 1 次左右，避开肥牛和重油汤底。"`，以及 `buildAnalysis`（L2315（page-index.html））`"瘦牛肉建议作为每周 1 次左右的变化项"`——瘦牛肉（牛腱、牛里脊等）高蛋白低脂肪且富含铁，膳食指南控的是畜禽肉总量（40–75g/天）与肥肉/加工肉，并无“瘦牛肉每周限 1 次”的依据；且牛肉全年供应，标为仅限秋冬不合买菜常识——建议改成：`seasonal: ["spring", "summer", "autumn", "winter"]`、`note: "选牛腱、牛里脊等瘦肉，避开肥牛和重油汤底。"`；`buildAnalysis` 改为`"瘦牛肉高蛋白且低脂，注意避开肥牛和重油重糖做法。"`。

4. 〔类别 A〕多款干货、肉类与工厂化菌菇的 `seasonal` 时令标注（page-index.html（page-index.html））：`soba`（荞麦面）标 `["spring", "summer"]`、`potato`（土豆）缺 `"summer"`、`shrimp`（明虾/河虾）标 `["spring", "summer"]`、`skinless-duck`（去皮鸭肉）标 `["autumn", "winter"]`（及 L2317（page-index.html） `"去皮鸭肉适合作为秋冬变化项"`）、`shiitake/enoki/king-oyster/shimeji` 标 `["autumn", "winter"]`、`celtuce`（莴笋）标 `["spring", "summer"]`——干挂面、土豆（夏季正值北方新土豆上市）、鲜虾（秋虾肥美且全年养殖）、鸭肉（传统食养以夏秋吃鸭为主且全年供应）以及金针菇/杏鲍菇/海鲜菇/香菇（均已周年工厂化栽培）均不限于上述季节；莴笋应季为春秋季，夏季易抽薹发苦——建议改成：除 `celtuce` 改为 `["spring", "autumn"]` 外，其余各项 `seasonal` 均改为四季 `["spring", "summer", "autumn", "winter"]`；L2317（page-index.html） 去掉`"适合作为秋冬变化项"`，改为`"鸭肉选去皮瘦肉，清炖后记得撇去表面浮油。"`。

5. 〔类别 A〕`FOODS.fibers`（`id: "eggplant"`，page-index.html（page-index.html））原文 `name: "茄子少油"`——把做法写进了食材名，导致生成的菜谱标题和食材清单拼接出`"清蒸茄子少油"`、`"所需食材：……茄子少油"`等病句——建议改成：`name: "茄子"`（保留 `note: "容易吸油，优先蒸熟后凉拌。"`）。

6. 〔类别 A〕`FOODS.proteins`（`id: "chicken"` 与 `id: "chicken-leg"`，page-index.html（page-index.html））原文 `name: "去皮鸡肉"`（`note: "鸡胸或去皮鸡腿，少油。"`）紧邻 `name: "去皮鸡腿"`——两项概念包含重叠，且前者配图（`imageKey: "Chicken Breast"`）实际就是鸡胸肉——建议改成：`chicken` 改为 `name: "鸡胸肉"`、`alt: "鸡胸肉"`、`note: "脂肪极低，切片腌一下再快炒或水煮更嫩。"`，与 `去皮鸡腿` 清晰区分。

7. 〔类别 A〕`FOODS.proteins`（`id: "edamame"`，page-index.html（page-index.html））原文 `note: "毛豆属于豆类蛋白，也有碳水；适合作为蛋白补充，不当纯瘦蛋白无限加。"`——毛豆是鲜大豆（不是红豆、绿豆这类高淀粉杂豆），每 100g 可食部含蛋白约 13g、脂肪约 5g、净碳水约 6–7g；它热量高于纯瘦肉的主因是含一定植物油脂，只提碳水不提脂肪不准确——建议改成：`"鲜大豆类，蛋白高但也含少量植物油脂和碳水，按正常蛋白份量吃即可。"`。

8. 〔类别 A〕`FOODS.carbs`（`id: "pumpkin"`，page-index.html（page-index.html））原文 `note: "适量，升糖略快，不叠米饭。"`——未区分普通老南瓜（水分高、碳水仅约 5–6g/100g、血糖负荷 GL 很低，100g 顶不上一份主食）与贝贝/板栗南瓜（碳水约 15g/100g，才近似主食），笼统写“升糖略快、不叠米饭”易误导份量判断——建议改成：`"贝贝/板栗南瓜可替代主食（不叠米饭）；普通老南瓜水分多、热量低，可略放宽份量。"`。

9. 〔类别 A〕`FOODS.carbs`（`id: "sweet-potato"`，page-index.html（page-index.html））原文 `"适合蒸烤后分装"`，及 `buildAnalysis`（L2348（page-index.html））原文 `"主食吃硬不吃软、放凉一点更稳；晚餐七八分饱，主食减量。"`——烤红薯淀粉高度糊化、麦芽糖增加，GI 可升至 80 以上（远高于蒸煮的 55–65），减脂应优先蒸煮而非烤；另外“吃硬不吃软、放凉一点”作为普适要求对肠胃偏弱人群易致消化不良，应表述为避免过度煮烂、少吃软烂粥——建议改成：`sweet-potato` 改为`"午餐约 1 拳、晚餐约半拳；优先蒸或煮，比烤红薯更稳血糖。"`；`buildAnalysis` L2348（page-index.html） 改为`"主食尽量粒粒分明、少喝熬烂的白粥；晚餐七八分饱，主食减半。"`。

10. 〔类别 A〕`.source-note`（page-index.html（page-index.html））原文 `"食物交换份对照：蛋白优先……"`，以及 `FOODS.proteins` `shrimp/fish/lean-beef`（L1842（page-index.html）、L1843（page-index.html）、L1852（page-index.html））原文 `"食物交换份中属于优先蛋白"` / `"按食物交换份作为优先蛋白"` / `"食物交换份可用蛋白"`——“食物交换份”是临床营养学按每份 90 千卡做等热量定量互换的工具，并不给食材分“优先/可用”等级，也不是“纯牛奶不进午晚餐”的依据——建议改成：卡片去掉“食物交换份”字样（如 `shrimp` 改为`"高蛋白低脂肪，白灼、煮汤或少油煎都稳。"`，`fish` 改为`"优质低脂蛋白，适合清蒸、少油煎或炖菌菇汤。"`），页脚改称`"日常配餐参考：……"`。

11. 〔类别 A〕`FOODS.fibers` `celery`（page-index.html（page-index.html））原文 `priority: "低热量配菜"` 与 `priorityClass`（L2113（page-index.html））原文 `priority === "低热量配菜"` 返回 `"priority-medium"`——芹菜属深绿色茎叶菜，却被划进“低热量配菜”；且番茄、黄瓜、冬瓜、青椒等所有瓜茄根茎菜都标上与肉类/主食“中优先级”同款的橙色标签，容易让人误以为这些减脂好菜“不太推荐”；同时小白菜、芥蓝、白萝卜也属十字花科，分类口径不统一——建议改成：`celery` 归入 `"绿叶菜"`（或`"叶茎菜"`），番茄/黄瓜/冬瓜/青椒等改标 `"瓜茄根茎"`，且不套用代表降级的橙色。

12. 〔类别 A〕`buildAnalysis`（page-index.html（page-index.html））原文 `["corn", "potato", "taro", "lotus-root", "pumpkin"].includes(carb.id)`，以及 `buildFinalRecipe.portionNote`（L2519（page-index.html））原文 `${protein.name}约 1 个掌心`——山药（`yam`）是最常被当蔬菜配米饭吃的淀粉类食材，却被漏出“不叠米饭”提示列表；另外选到 `鸡蛋` 时，菜谱会显示`"鸡蛋约 1 个掌心"`，不符合鸡蛋论“个”计量的生活常识——建议改成：`buildAnalysis` 判断列表补入 `"yam"`（及 `"sweet-potato"`、`"purple-sweet-potato"`）；鸡蛋在份量说明中特判显示`"鸡蛋 1–2 个"`（`.plate-portion` L1682（page-index.html） 同步改为`"每餐约 1 掌心（鸡蛋 1–2 个）"`）。

13. 〔类别 A〕`COOKING_TEMPLATES` `stir-fry`（page-index.html（page-index.html））原文 `"蛋白回锅合拌，关火后再调味。"`、`soup`（L1928（page-index.html））原文 `"最后加入绿叶菜或半份荞麦面，少盐收尾。"`、`proteinStepForTemplate` `cold-mix`（L2469（page-index.html））原文 `"${protein.name}需要熟吃则先焯熟或煎定型，再切块拌入。"`——快炒关火后再加蒜、醋、酱油，激不出香气且生酱味重，应是**临出锅前调味翻匀**；干荞麦面需煮 4–6 分钟且易糊汤，不能像绿叶菜那样最后 30–60 秒直接下汤收尾；凉拌选到虾、鸡蛋、毛豆时写“需要熟吃则先焯熟或煎定型，再切块拌入”脱离实际做菜方式——建议改成：`stir-fry` 改为`"蛋白回锅合拌，临出锅前加少许调料翻匀。"`；`soup` 改为`"如需加荞麦面，先另锅煮熟捞入汤中，最后下绿叶菜烫 30–60 秒，少盐收尾。"`；`cold-mix` 改为`"${protein.name}提前煮熟或焯熟，放凉后切好拌入。"`。

14. 〔类别 A〕`FOODS.carbs` `soba`（page-index.html（page-index.html））原文 `"尽量 100% 荞麦"` 与 `quinoa`（L1828（page-index.html））原文 `"适合训练日午餐，口感轻。"`——超市里纯 100% 荞麦挂面极少且易断，对普通人更实用的标准是配料表以荞麦粉为主、少精白面粉；藜麦属低 GI 全谷物，日常减脂午晚餐都能吃，并非只限“训练日午餐”——建议改成：`soba` 改为`"选配料表以荞麦粉为主、少精白面粉的挂面，少酱拌或汤煮。"`；`quinoa` 改为`"低 GI 全谷物，饱腹感好，午晚餐拌菜或焖饭都合适。"`。

15. 〔类别 A〕`renderNhcView`（page-index.html（page-index.html））原文 `"已按本页食材池去掉药食同源材料。"` 与 README.md（README.md） 原文 `"药食同源材料（共 32 种）不进入食材池和食谱显示。"`——与页面实际展示不符：主食食材池中仍可见**芡实、薏苡仁、山药、赤小豆**（desktop-1-initial.png（desktop-1-initial.png）），卫健委食谱中（如华东·冬季·1600kcal 晚餐猪心汤，desktop-4-nhc.png（desktop-4-nhc.png））也仍显示**大枣、枸杞子、生姜**，以上均属国家卫健委药食同源目录——建议改成：page-index.html（page-index.html） 改为`"食谱摘自国家卫健委《成人肥胖食养指南（2024年版）》附录 3，已略去部分偏药膳类药材。"`；README.md（README.md） 改为`"部分偏药膳类药食同源材料（共 32 种）不列入食材池，日常常见的山药、枸杞、大枣等按原食谱保留。"`。

---

#### B. 防御性表达

16. 〔类别 B〕`.source-note`（page-index.html（page-index.html））原文 `"12 小时夜间轻断食是可选习惯，不是强制医学建议。"`——全页未在任何功能或文案里提倡轻断食，页脚突然引入再免责，属于无端叠甲——建议改成：直接删除该句。

17. 〔类别 B〕多处反复自证“只用你选的食材生成”：`#final-recipes-title + p`（page-index.html（page-index.html） `"才生成一张和当前选择绑定的执行菜谱"`）、`renderAnalysis`（L2368（page-index.html） `"最终菜谱只绑定你已选的食材"`）、`buildAnalysis`（L2336（page-index.html） `"最终菜谱会只使用当前选中的食材生成"`）、`buildFinalRecipe.why`（L2523（page-index.html） `"这张菜谱由当前选择生成……"`）以及 README.md（README.md）（`"只用你选的食材生成执行卡……（只画炊具与做法，不画具体菜品）"`）——按所选食材生成菜谱是用户默认预期，反复用“才生成”“只绑定”“不画具体菜品”提前解释，带有明显的开发自辩腔——建议改成：L1662（page-index.html） 改为`"按你的搭配生成一餐做法与份量参考。"`；L2368（page-index.html） 改为`"当前按${label}推荐当季食材。"`；删去 L2336（page-index.html） 后半句与 L2523（page-index.html） 整段`适配原因`；README.md（README.md） 改为`"根据已选食材生成做菜卡，含工具、耗时、少油要点、做法步骤和家人加量写法；顶部展示已选食材图与对应做法示意图。"`。

18. 〔类别 B〕多条食材 `note` 预设质疑或说教式否定：`chicken-leg`（page-index.html（page-index.html） `"去皮少油，不等于带皮鸡腿；比鸡胸更好入口。"`）、`soba`（L1832（page-index.html） `"荞麦面半份可以……"`）、`edamame`（L1850（page-index.html） `"不当纯瘦蛋白无限加"`）、`apple`（L1893（page-index.html） `"不替代正餐蛋白和蔬菜"`）、`walnut`（L1897（page-index.html） `"不随手抓"`）——名称本身已写明“去皮鸡腿”、加餐本就与正餐分离，用辩解/训斥口吻反而生硬——建议改成：`chicken-leg` 改为`"去皮后脂肪低，比鸡胸肉更嫩、更好入口。"`；`apple` 改为`"升糖慢，下午加餐半个到 1 个刚好。"`；`soba`/`edamame`/`walnut` 按第 1、7、14 条正面表述。

19. 〔类别 B〕“时令不强制排除”与“加餐不默认添加”四处铺垫：`.quick-random-note`（page-index.html（page-index.html） `"不知道怎么选时点这里：会自动按当前时令填好主食、蛋白、蔬菜和做法模板；水果 / 坚果加餐仍需自己手动选。"`）、`.result-panel`（L1671（page-index.html） `"时令会参与排序，但不强制排除家里已有食材。"`）、`buildAnalysis`（L2344（page-index.html）、L2350（page-index.html））、`summary-snack`（L1648（page-index.html））——反复向用户说明“为什么随机没给加餐”“为什么非当季还能选”，喧宾夺主——建议改成：`.quick-random-note` 精简为`"不知道吃什么？点一下按当季配好一餐。"`；时令说明仅留一处`"当季食材排在前面，家里现有的也能直接选。"`；加餐说明只留在 `+ 可选加餐` 下：`"正餐外按需选，水果 1 拳 / 天，坚果约 10g / 天。"`，删去其余重复边界声明。

20. 〔类别 B〕`buildFinalRecipe.keyJudgement`（page-index.html（page-index.html））原文 `"${template.keyPoint}；${fiberDish}单独按对应做法处理，不和${protein.name}糊成一锅。"`——为了合理化程序把蛋白和蔬菜拆成两道菜名，强加一句情绪化的“不糊成一锅”，既防御又违背同锅快炒/汤煮做法——建议改成：仅保留 `${template.keyPoint}`；当蔬菜做法确实与蛋白不同时补一句`"蔬菜另按${dishVerbForTemplate(fiberTemplateId)}处理，口感更清爽。"`。

---

#### C. 前后矛盾

21. 〔类别 C〕主食份量在全页出现 5 种冲突口径：`summary-carb`（page-index.html（page-index.html） `"减脂者默认 0.5 个拳头"`）、`buildAnalysis`（L2307（page-index.html） `"0.5 个拳头起步"`）、`.plate-portion` 与 `portionNote`（L1687（page-index.html）、L2519（page-index.html） `"约 0.5-1 个拳头；晚餐偏 0.5 拳"`）、`sweet-potato/purple-sweet-potato`（L1826（page-index.html）–L1827（page-index.html） `"拳头量起步，晚餐减半"`）、`oats`（L1829（page-index.html） `"半碗内起步"`——“内”表上限、“起步”表下限，4 字内自相矛盾）以及 `buildFinalSteps`（L2491（page-index.html） `"减脂者半份"`）——同一屏里左右说法互相打架（见 desktop-2-random.png（desktop-2-random.png））——建议改成：全页统一为`"午餐约 1 拳，晚餐约半拳"`（简写`"0.5–1 拳，晚餐偏半拳"`）；`oats` 改为`"纯燕麦片水煮（非速溶甜麦片），干重约 30–40g（煮好约半碗）。"`；步骤 1 改为`"${carb.name}按午餐 1 拳、晚餐半拳备好，家人另加。"`。

22. 〔类别 C〕页脚“优先食材”清单（`.source-note`，page-index.html（page-index.html） 原文 `"蛋白优先鸡肉、瘦牛肉片、鱼类……主食优先玉米、燕麦、红薯、山药、南瓜、土豆"`）与 `FOODS` 实际评级（L1833（page-index.html）–L1852（page-index.html））——卡片上把玉米、土豆、山药、南瓜、瘦牛肉片全部标成橙色`"中"`级（瘦牛肉还限每周 1 次），页脚却宣称它们“优先”，反而标`"高"`的糙米、藜麦、紫薯、小米、荞麦面在页脚缺席——建议改成：删去页脚与卡片冲突的枚举，改为统一原则`"午晚餐主食优先粗粮薯类，蛋白优先鱼虾禽蛋豆制品及瘦肉，蔬菜占半盘。"`（同步调顺瘦牛肉评级与文案）。

23. 〔类别 C〕Hero `.lead`（page-index.html（page-index.html））与 README.md（README.md） 原文 `"同一锅菜，不必拆成两套饭"`，对比 `buildFinalRecipe.keyJudgement`（L2521（page-index.html））原文 `"${fiberDish}单独按对应做法处理，不和${protein.name}糊成一锅"`——前面强调同一锅菜，生成菜谱后却要求把菜和肉分开做、不要放一锅，尤其是汤煮与快炒模板直接自打脸——建议改成：`.lead` 改为`"减脂者主食减量，家人正常加主食；一家人同桌吃，不用另开小灶。"`；`keyJudgement` 移除强制拆锅说法（见第 20 条）。

24. 〔类别 C〕步骤 4 模板步骤 `COOKING_TEMPLATES["stir-fry"].steps`（page-index.html（page-index.html） `"蛋白回锅合拌，关火后再调味"`）与最终菜谱 `buildFinalSteps`（L2488（page-index.html）–L2496（page-index.html））——实测见 desktop-2-random.png（desktop-2-random.png）：最终菜谱第 2 步把瘦猪肉炒熟盛出，第 3 步只炒了芹菜木耳，第 4 步直接分盘，**肉从未回锅，全程也没有任何调味步骤**，与第 4 步模板卡内容脱节——建议改成：蛋白与蔬菜同属 `stir-fry` 时，第 3 步写明`"用锅内余油加一勺水汽炒熟${fiberNames}，倒回${protein.name}，临出锅前加少许低钠酱油、蒜或胡椒翻匀。"`（确保其他模板的最终步骤也与模板卡一致）。

25. 〔类别 C〕`COOKING_TEMPLATES` `steam-pan`（page-index.html（page-index.html））与 `TEMPLATE_VERBS["steam-pan"]`（L2012（page-index.html））原文 `title: "蒸后拌模板"`、动词 `"蒸后拌"`，对比步骤 2 原文 `"蛋白少油煎或焖到熟透"` 及工具 `"蒸锅 + 不粘锅"`——名称叫“蒸后拌”，实际是“蒸主食 + 不粘锅少油煎焖蛋白”，套到 `steadyMeals`（L2042（page-index.html））还会生成`"蒸后拌去皮鸡腿"`这样名实不符的菜名——建议改成：`title: "蒸主食 + 少油煎焖模板"`，`TEMPLATE_VERBS["steam-pan"]` 改为 `"少油煎焖"`（对应菜名`"少油煎焖去皮鸡腿"`）。

26. 〔类别 C〕`renderRecipeCard`（page-index.html（page-index.html））与 README.md（README.md） 原文 `"2-4 步做法"`——代码 `buildFinalSteps`（L2488（page-index.html）–L2496（page-index.html））恒定生成 4 步（其中第 4 步只是机械分盘），而模板卡恒定 3 步，“2-4 步”与实际不符——建议改成：标题统一改为`"做法步骤"`（README.md（README.md） 改为`"简明做法步骤"`）。

27. 〔类别 C〕`buildAnalysis`（page-index.html（page-index.html））原文 `"时令食材会加分，但家里已有的非时令食材也可以用。"`——页面并无任何评分机制（菜谱角标只写`"已生成"`，时令仅决定卡片排在前面与随机筛选），说“会加分”与实际功能矛盾——建议改成：`"当季食材会优先排在前面，家里现有的也能直接选。"`。

28. 〔类别 C〕`buildAnalysis`（page-index.html（page-index.html）、L2349（page-index.html））原文 `"优先清蒸、白灼、汤煮、凉拌、少油快炒"` / `"推荐清蒸、白灼、汤煮、凉拌、少油快炒"`——只列了 5 种做法，漏掉了页面内置的第 6 种模板 `steam-pan`（蒸后拌/少油煎焖），导致用户选中第 6 种模板时分析区反而只推荐另外 5 种——建议改成：补全第 6 种做法（`"推荐清蒸、白灼、汤煮、凉拌、少油快炒或少油煎焖"`），且仅保留一处，删去另一处重复列举。

29. 〔类别 C〕`FOODS.snacks`（`id: "cherry"`，page-index.html（page-index.html））原文 `"按 1 拳总量，不和其他水果叠加。"`，对比 `buildAnalysis`（L2342（page-index.html））`"水果合计按 1 拳 / 天"` 及交互允许选 2 种加餐（L2207（page-index.html））——一方面说“水果合计 1 拳”（允许搭配），另一方面樱桃又写“不和其他水果叠加”（卫健委食谱示例也常上午柚子 80g + 下午苹果 100g 搭配）——建议改成：`"低 GI 水果，全天所有水果合计控制在 1 拳左右（约 150–200g）。"`。

30. 〔类别 C〕热量单位与餐次简称不统一：page-index.html（page-index.html）、L2746（page-index.html）、L2772（page-index.html） 用 `"1200kcal / 1400kcal / 1600kcal"`，README.md（README.md） 用 `"1200/1400/1600 千卡"`；餐盘格 L1677（page-index.html） 写 `"中晚餐"`，L1682（page-index.html） 写 `"午晚"`——普通用户在手机微信上看中文“千卡”更直观，相邻餐盘格用语也应一致——建议改成：页面热量统一改为`"1200 千卡"` / `"1400 千卡"` / `"1600 千卡"`（窄屏可去空格为`"1200千卡"`）；餐盘格统一用`"午晚每餐"`或`"每餐"`。

---

#### D. 不必要的表达（重复、啰嗦、内部说明、术语堆砌）

31. 〔类别 D〕`buildFinalRecipe` 与 `renderRecipeCard`（page-index.html（page-index.html），见 desktop-2-random.png（desktop-2-random.png））——一张菜谱卡内部严重复读：① 模板名重复出现 5–6 次；② `template.keyPoint` 在 `做法示意`（L2595（page-index.html））与 `关键判断`（L2521（page-index.html））紧邻逐字复读 2 遍；③ `tags: ["当前选择", template.title, "照着做"]` 与角标 `scoreLabel: "已生成"` 几乎无信息量；④ `适配原因`（L2523（page-index.html） `"这张菜谱由当前选择生成：主食是……"`）纯复述标题；⑤ `少油改法`（L2524（page-index.html））与 `失败兜底` 重复；⑥ `家人加量`下写`"家人：……"`、`减脂份量`下写`"减脂者：……"`前缀重复；⑦ 蛋白与蔬菜同做法时菜名叠词（`"少油快炒瘦猪肉 + 少油快炒芹菜、木耳"`）——建议改成：删去`"当前选择"`、`"照着做"`、`"已生成"`及整段`适配原因`；`做法示意`副文案改为`"${template.tools} · 约 ${template.time}"`；将`少油改法`并入`关键判断`改名`"少油要点"`；去掉`家人：`、`减脂者：`重复前缀；同模板菜名合并动词，如`"少油快炒：瘦猪肉 + 芹菜、木耳（配小米 / 二米饭）"`。

32. 〔类别 D〕`buildAnalysis`（page-index.html（page-index.html），见 desktop-2-random.png（desktop-2-random.png））——选齐后一次性输出 9 条，第 1 条重复餐盘主食量、第 2 条与第 8 条重复列举 5 种做法、第 4/5/9 条分别复读模板/加餐/时令，且第 8 条不管选了什么菜都硬贴一串`"勾芡、糖醋、红烧糖汁、蜜汁、照烧甜酱、重油卤肉、软烂粥"`，导致桌面侧栏溢出截断——建议改成：精简为 3–4 条直击重点的提示（缺项或特殊食材提醒 + `"进餐顺序：先吃蔬菜，再吃蛋白，最后吃主食。"` + `"调味少糖、少勾芡，晚餐七八分饱。"`），删去第 4、5、9 条及重复的推荐做法列表。

33. 〔类别 D〕初始态 4 处同义反复“选完四步再生成菜谱”：`#final-recipes-title + p`（page-index.html（page-index.html））与紧挨其下的 `.empty`（L2683（page-index.html） `"先选完主食、蛋白、蔬菜和做法模板，再生成最终菜谱。"`）、`renderAnalysis`（L2368（page-index.html））以及 `buildAnalysis`（L2301（page-index.html））——见 desktop-1-initial.png（desktop-1-initial.png） 左下角，两句几乎一模一样的话相隔 10px 叠在一起——建议改成：`#final-recipes-title + p` 改为`"按你的选择生成一餐份量与做法。"`；空状态改为`"在上方选好主食、蛋白、蔬菜和做法，这里就会生成菜谱。"`；`buildAnalysis` 空状态改为`"当前按${seasonLabel}排序，依次选好左侧四步，或点上方“一键随机”。"`。

34. 〔类别 D〕`seasonText`（page-index.html（page-index.html））与 `renderFoodCard`（L2147（page-index.html））原文 `"春季 / 夏季 / 秋季 / 冬季"`——每张全年食材卡末尾都缀 14 个字符，手机端多折 1–2 行（见 mobile-1-initial.png（mobile-1-initial.png））——建议改成：四季齐备显示`"全年"`，其他季节紧凑合并为`"秋冬"`、`"春夏"`、`"春夏秋"`，以中点隔开如`"蒸煮后放凉更稳，避免油炸 · 全年"`。

35. 〔类别 D〕页脚第一段 `.source-note`（page-index.html（page-index.html））原文 `"食物交换份对照：蛋白优先鸡肉……纯牛奶放早餐或加餐……少选白面条、白馒头和包子……低 GI 水果包括……"`——混杂页内没有的牛奶、馒头、包子与轻断食，且和卡片自身分级打架，属于早期文档遗留——建议改成：整段精简为`"日常参考：午晚餐半盘蔬菜、四分之一盘蛋白、四分之一盘粗粮薯类主食；少吃精白面食，牛奶和水果放早餐或加餐（水果约 1 拳 / 天，坚果约 10g / 天）。"`（注：保留紧随其后的第二段免责声明`"本文只做日常执行参考，不能替代营养师建议。"`，最多将`"本文"`微调为`"本页"`）。

36. 〔类别 D〕英文前缀、术语堆砌、生硬量词与冗余 UI 自述：
    - `.brand-lockup`（L1505（page-index.html））`"Food Pool · 食养选餐器"`；
    - `.view-switch`（L1540（page-index.html））`"配餐选餐"`（两“餐”重沓）；
    - `.lead`（L1511（page-index.html））与步骤 3（L1615（page-index.html））`"主食 1 个 + 蛋白 1 个 + 蔬菜 / 高纤维 1-2 个"`（量词“个”别扭，“高纤维”偏术语）；
    - 步骤 3 按钮（L1623（page-index.html））`"完成蔬菜选择"`；
    - `nhc-view` 导语（L1547（page-index.html））`"按地区、季节、热量筛选一日食谱；默认华东、当前季节、1600kcal。"`（下方选中按钮已呈现默认值）；
    - 正文产品/健身术语：`"执行卡"`（L2564（page-index.html））、`"失败兜底"`（L2582（page-index.html））、`"蛋白主轴"`（L2321（page-index.html））、`"覆盖了蔬菜体积"`（L2332（page-index.html））、`"低加工主食"`（L2310（page-index.html））、`"低频变化项"`（L1854（page-index.html）/L2319（page-index.html））、`"杂粮饭轮换项"`（L1839（page-index.html））、`"家常替换项"`（L1831（page-index.html））、步骤里机械的`"按xx处理："`（L2465（page-index.html）–L2483（page-index.html））——
    ——面向微信端做家常菜的普通人，术语与程序腔过多——建议改成：`.brand-lockup` 改为`"食养选餐器 · 家常减脂搭配"`；按钮 1 改为`"自由配餐"`；`.lead` 改为`"主食 1 样 + 蛋白 1 样 + 蔬菜 1–2 样，再选做法。减脂者少吃主食，家人正常加主食；一家人同桌吃，不用另开小灶。"`；`"蔬菜 / 高纤维"` 统一改为`"蔬菜 / 菌菇"`；`"完成蔬菜选择"` 改为`"选好了，去选做法"`；`nhc-view` 导语改为`"按地区、季节和全天热量，查看《成人肥胖食养指南》一日参考食谱。"`；术语依次改为`"做菜要点"`、`"翻车补救"`、`"这餐主菜"`、`"够撑起半盘蔬菜"`、`"粗粮或薯类主食"`、`"偶尔换换口味"`、`"可与糙米轮换"`、`"可替代白米饭"`，步骤直接写动词（如`"瘦猪肉切薄，少油快炒到刚熟先盛出。"`）。

37. 〔类别 D〕食材正文重复自身标题名，以及 README.md（README.md） 夹杂内部演进术语：`FOODS` `soba`（L1832（page-index.html） `"荞麦面半份可以……"`）、`edamame`（L1850（page-index.html） `"毛豆属于……"`）、`skinless-duck`（L1853（page-index.html） `"鸭肉只选去皮瘦肉……"`）；README.md（README.md） 原文 `"单一食材池：共 100 种，大部分来自卫健委食谱——在 84 套食谱中出现 ≥5 套的食材入选，另保留少量原有常见食材（如西兰花、豆腐、核桃仁）"`——卡片标题已是食材名，正文重复白占行高；README 功能区出现“单一”“原有”等内部迭代术语——建议改成：三张卡片正文去掉开头重复食材名；README.md（README.md） 精简为`"食材池：共 100 种家常食材（以卫健委食谱高频食材为主，补充西兰花、豆腐、核桃仁等常见项），支持按名称搜索；油盐等调味品不计入。"`（“≥5 套”筛选条件移入“数据来源与生成”节）。

---

### 第二部分：视觉美化（剩余问题清单，共 12 条，按优先级排序）

1. 〔高·桌面侧栏防截断〕`.result-panel`（`@media (min-width: 1040px)`，page-index.html（page-index.html））——见 desktop-2-random.png（desktop-2-random.png）、desktop-3-search.png（desktop-3-search.png） 右栏，`.result-panel` 设置 `max-height: calc(100vh - 36px); overflow-y: auto; scrollbar-gutter: stable;` 后，末条分析文字被底部齐腰硬切（“非时令食材也可以用”仅露上半截），且系统默认隐藏滚动条无任何溢出提示，同时 `scrollbar-gutter: stable` 导致内部卡片右偏形成一条空沟——移除 `scrollbar-gutter: stable`，改设 `scrollbar-width: thin; scrollbar-color: #c2cfc0 transparent; padding: 18px 18px 28px;`，用纯 CSS 多层背景（`background-attachment: local, local, scroll, scroll` 在底边叠 `28px` 纸白遮罩与 `12px` `rgba(26,42,32,0.10)` 轻阴影）提供滚动提示；同时将 `.plate-box` 略收为 `padding: 8px 11px;`、`.analysis-list li` 收为 `padding: 6px 0 6px 13px; line-height: 1.5;`（`::before` 改 `top: 13px`）——900px 常见桌面屏下侧栏更紧凑且左右对称，内容溢出时底部有自然渐变阴影提示可滚动，不再像文字崩断。

2. 〔高·手机首屏减重〕`.hero`、`h1`、`.season-options`、`.meal-progress`、`.food-card`（`@media (max-width: 719px)`，page-index.html（page-index.html））——见 mobile-1-initial.png（mobile-1-initial.png），在 375px 微信窗口中，Hero（两行 34px 标题 + 3 行导语 + 2 行时令按钮 + 快捷随机卡）+ 视图切换 + 进度条 + 搜索框合计超 720px，首屏连第一排食材卡都露不出来——在 `@media (max-width: 719px)` 下将 `.hero` 收为 `padding: 12px 12px 10px; gap: 8px;`、`h1` 调为 `font-size: 26px; line-height: 1.2; margin-top: 6px;` 且 `.hero-title-line { display: inline; }`（省约 40px）；在 `360px–719px` 区间将 `.season-options` 改为 `grid-template-columns: repeat(6, minmax(0, 1fr)); gap: 4px;`、`.season-option` 设为 `min-height: 36px; padding: 4px 2px; font-size: 12.5px;`（6 个两字按钮收为 1 行，再省约 46px，`<360px` 回退 3 列）；`.quick-random-card` 缩为 `padding: 8px 10px; gap: 6px;`；`.meal-progress` 缩为 `padding: 6px;`、`.progress-step` `min-height: 44px; gap: 3px;`、`.progress-number` `width: 28px; height: 28px; font-size: 12px;`；`.food-card` 图区收为 `height: 80px`（`grid-template-rows: 80px 1fr; min-height: 136px;`）——手机首屏纵向压缩约 140–160px，微信打开即可在首屏直接看到主食卡片并点选。

3. 〔高·菜谱卡层级与视觉统一〕`.recipe-combo-image`、`.recipe-body`、`.recipe-execution`、`.execution-grid`、`.recipe-card ol`（page-index.html（page-index.html））——见 desktop-2-random.png（desktop-2-random.png）、mobile-2-random.png（mobile-2-random.png）：① `.recipe-combo-image` 与内部 `img` 同时设了 `background: #f6f8f3` 又对 `img` 开启 `mix-blend-mode: multiply`，产生双倍叠底发灰；② 卡内并存 `#ffffff / #f6f8f3 / #fbfcf7 / #f1f5ec` 四种近似浅底，观感斑驳；③ `h3` 仅 `16px`、`.recipe-label` 仅 `12px`（反比 `14px` 正文小），最重要的步骤列表沉底且无区分；④ 桌面端 `.execution-grid` 仍为 2 列，“难度：简单”占着 320px 宽空盒——删去 `.recipe-combo-image img` 的 `background`（仅保留容器 `#f4f7f1`），竖分割线淡化至 `rgba(217,223,210,0.45)`；统一 `.recipe-method` 与 `.execution-item` 为 `#f4f7f1`，`.recipe-execution` 改白底加 `1px solid #dfe7da; padding: 12px; gap: 10px;` 且内部 `.recipe-block` 加 `border-top: 1px solid #eaf0e6; padding-top: 8px;`；提大 `.recipe-title-row h3` 至 `19px`（手机 `17px`）、`.recipe-label` 至 `13px; font-weight: 700;`；`@media (min-width: 720px)` 下 `.execution-grid` 改为 `grid-template-columns: repeat(4, minmax(0, 1fr));`；`.recipe-card ol` 放入浅绿重点框 `background: #f5f9f3; border: 1px solid #dce7d8; border-radius: var(--radius-md); padding: 12px 14px; gap: 10px;`，编号圆圈改为实心绿 `width: 22px; height: 22px; background: var(--green); color: #fff;`（对比度 5.99:1，正文对比度 14.66:1）——食材横幅更通透，卡内底色干净统一，桌面端执行卡省高约 65px，下厨看手机一眼直达编号步骤。

4. 〔高·卫健委食谱视图留白与网格重构〕`.shell[data-view="nhc"] .hero`、`.nhc-view`、`.nhc-options`、`.nhc-meal`、`.nhc-dishes`（page-index.html（page-index.html）、L1277-L1439（page-index.html））——见 desktop-4-nhc.png（desktop-4-nhc.png）、mobile-4-nhc.png（mobile-4-nhc.png）：① 桌面端切到食谱视图后，`.hero` 左侧仍留 68px 大标题和选餐导语，右半幅全空；② `.nhc-card` 撑满 1180px，右列菜品悬在 500px 外的空白中央，加餐行右空 85%；③ 手机端三组筛选按钮分别采用 flex 4+3、flex 4（右空）与 grid 3（铺满），右缘参差不齐，且 `.nhc-meal` 左侧 56px 餐次列在 5 道菜旁留出整条垂直空白、挤压右侧宽度——`.shell[data-view="nhc"] .hero` 收紧为 `padding: 14px 20px; gap: 4px;`，其内 `h1` 调为 `font-size: 28px; line-height: 1.2;`、`.hero-title-line { display: inline; }`，隐藏仅属选餐模式的 `.lead`；`@media (min-width: 1040px)` 给 `.nhc-view` 设 `max-width: 920px; width: 100%; justify-self: center;`；为 `.nhc-dishes li` 增设轻质卡片底 `padding: 9px 12px; border-radius: var(--radius-sm); background: #f9fbf7; border: 1px solid #e9efe5;`（次级字 `#536056` 对比度 6.35:1），`gap: 8px 12px;`；`@media (max-width: 719px)` 下 `[data-role="nhc-region"]` 与 `[data-role="nhc-season"]` 改为 `display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 6px;`，按钮设 `min-width: 0; padding: 0 4px; font-size: 13.5px;`；`@media (max-width: 560px)` 将 `.nhc-meal` 改为 `grid-template-columns: 1fr; gap: 8px;`——桌面端视距集中、菜品成块易扫读；手机端三组筛选项右缘对齐，菜品获得 100% 满宽。

5. 〔中·桌面端三层对齐体系修正〕`.view-switch`、`.meal-progress`、`.result-panel`（`@media (min-width: 1040px)`，page-index.html（page-index.html）、L1441-L1451（page-index.html））——见 desktop-1-initial.png（desktop-1-initial.png），页面上方依次出现 `1180px`（Hero）→ `420px`（视图切换）→ `760px`（步骤条）→ 左 `1fr` + 右 `390px` 两栏，形成阶梯状错位，且只控制左栏四步的 `.meal-progress` 悬在两栏正上方——在 `@media (min-width: 1040px)` 下将 `.meal-progress` 改为 `grid-column: 1 / 2; width: 100%; justify-self: stretch;`，`.result-panel` 改为 `grid-column: 2 / 3; grid-row: 3 / span 3;` 与进度条顶边齐平；`.view-switch` 调为 `width: min(360px, 100%); padding: 3px;`，桌面端按钮 `min-height: 40px;`（手机保持 `44px`）——左栏从步骤条、搜索框、选餐区到最终菜谱垂直成线，右栏组合分析更高更紧凑，整体网格秩序感更强。

6. 〔中·食材卡标签降噪与层次强化〕`.food-card`、`.food-title`、`.chip`、`.chip.source`、`.food-note`（page-index.html（page-index.html））——见 desktop-1-initial.png（desktop-1-initial.png）、mobile-1-initial.png（mobile-1-initial.png），卫健委食材卡同时叠 3 个色块药丸（`主食杂豆` + `时令` + `卫健委指南 2024`）折成两行，视觉权重盖过 `15px` 食材名，同屏 20 余张卡显得花哨拥挤——`.chip` 略收为 `min-height: 19px; padding: 1px 7px; font-size: 11px;`；`.chip.source` 降噪为轻描边 `background: transparent; border: 1px solid #d5ded2; color: #526056; font-weight: 500;`（白底对比度 6.63:1，选中底 6.16:1）；`.chip.seasonal` 调柔至 `background: #f9eed0; color: #664807;`（对比度 7.28:1）；`.food-card` 加强卡片感 `border-color: #d3dcd0; box-shadow: 0 1px 2px rgba(26,42,32,0.035);`；`.food-card-body` 调为 `padding: 9px 10px 11px; gap: 6px;`；`.food-title strong` 增至 `15.5px; color: var(--ink);`；`.food-note` 设为 `color: #4b584e; line-height: 1.48;`（对比度 7.49:1）——每卡最多 1–2 个彩色主标签，食材名成为绝对第一落眼点，整页清单清爽度大幅提升。

7. 〔中·进度条连接线居中与当前态强化〕`.progress-step`、`.progress-number`（page-index.html（page-index.html））——见 mobile-1-initial.png（mobile-1-initial.png） 与 desktop-3-search.png（desktop-3-search.png）：① `.meal-progress` 设了 `gap: 8px`，连接线却对称写死 `left: calc(50% + 24px); right: calc(-50% + 24px);`，未抵消 8px 列距，导致横线肉眼可见偏左（左空 7px、右空 15px）；② 全部步骤已选后再展开步骤 1 时（见搜索图），圆圈“1”与未展开的“2/3/4”几乎没有视觉差异——将连接线改为 `left: calc(50% + 22px); right: calc(-50% + 14px);`（左右距 34px 圆圈严格各留 5px；手机圆圈改 28px 时对应 `top: 17px; left: calc(50% + 19px); right: calc(-50% + 11px);`）；为当前展开步增加 `.progress-step.is-active { background: #edf5ef; }` 与 `.progress-step.is-active .progress-number { box-shadow: 0 0 0 4px rgba(47, 111, 79, 0.24); }`——步骤连接线在所有屏宽下严格居中，重新展开已完成步骤时当前状态一目了然。

8. 〔中·桌面主标题比例与跨平台字体栈优化〕`h1`、`.lead`（page-index.html（page-index.html）、L1093-L1095（page-index.html））——见 desktop-1-initial.png（desktop-1-initial.png），桌面端 `h1` 达 `68px`（是 `h2` 22px 的 3.1 倍），字体栈含 `"SimSun"`（在 Windows 易回退为锯齿点阵宋体），且 `h1` 下方无间距，`怎么配` 几乎紧压 `.lead`——字体栈改为 `"Songti SC", "Noto Serif CJK SC", "Source Han Serif SC", "PingFang SC", "Microsoft YaHei", serif;`（剔除 `"SimSun"`），桌面端字号改为 `font-size: clamp(32px, 3.6vw, 46px); line-height: 1.18; letter-spacing: -0.02em;`；为 `.lead` 补上 `margin-top: 10px;`（手机 `6px`）——Hero 头部比例克制舒展、桌面省高约 55px，Windows/macOS/Linux 渲染锐利一致，标题与导语不再粘连。

9. 〔中·搜索空态网格塌陷与清除钮配色〕`.food-search input`、`.food-search-hint`、`.food-grid > .food-search-hint`（page-index.html（page-index.html）、L2165-L2170（page-index.html））——见 desktop-3-search.png（desktop-3-search.png） 及代码：`renderFoodGrids` 无匹配时向多列 `.food-grid` 插入 `<p class="food-search-hint">`，因缺少 `grid-column: 1 / -1`，提示会被挤在最左 148px 单格里；顶部 `"匹配 14 种"` 横条占满全宽显得突兀；浏览器默认 `input[type="search"]` 的清除叉号呈蓝色，破坏绿色食养色系；聚焦外环 `rgba(40,100,70,0.14)` 偏弱——补加 `.food-grid > .food-search-hint { grid-column: 1 / -1; margin: 0; padding: 14px 12px; text-align: center; background: #f6f8f4; border: 1px dashed var(--line-strong); color: var(--muted); }`（对比度 6.19:1）；顶部 `.food-search > .food-search-hint` 改为紧凑胶囊 `display: inline-flex; padding: 3px 10px; border-radius: 999px; background: #e6f0e6; font-size: 12px; font-weight: 600;`（对比度 8.45:1）；搜索框聚焦环加强至 `box-shadow: 0 0 0 3px rgba(40, 100, 70, 0.24);`，并覆写 `input[type="search"]::-webkit-search-cancel-button`（`-webkit-appearance: none; width: 16px; height: 16px; cursor: pointer;` 配内联 `#536056` SVG 叉号）——空搜索结果优雅通栏居中，搜索反馈精致且全套配色统一。

10. 〔低·时令按钮当前态消歧与字号校准〕`.season-option`、`.season-option.is-current-season`（page-index.html（page-index.html））——见 desktop-1-initial.png（desktop-1-initial.png）、desktop-4-nhc.png（desktop-4-nhc.png），选中“自动”时，“冬季”同步显示绿虚线框 + 深绿字 + 角落圆点，易误以为双选或草稿态；按钮继承默认 16px 字号显得偏笨，且选中态角落圆点紧挨内边框——给 `.season-option` 设 `font-size: 13.5px; min-height: 36px;`；将 `.season-option.is-current-season:not([aria-pressed="true"])` 虚线改为柔和实线 `border: 1px solid #b9ccb9; background: #fbfdf9; color: #36473b;`（对比度 9.67:1）；圆点改用温暖琥珀色 `top: 6px; right: 6px; width: 5px; height: 5px; background: var(--orange);`，选中态加 `box-shadow: 0 0 0 1.5px #e4f1e8;` 隔开边框——“当前选中”与“当季提示”视觉语义清晰分离，控制区精致度提升。

11. 〔低·餐盘基线对齐与步骤/模板交互补全〕`.plate-box`、`[data-step="snack"]`、`button.template-card`、`.step-toggle`（page-index.html（page-index.html）、L683-L723（page-index.html）、L974-L996（page-index.html）、L1453-L1479（page-index.html））——见 desktop-2-random.png（desktop-2-random.png）：① 右栏`四分之一盘主食`中`"0.5 拳"`孤字换行，导致左右两格的食材名底线不齐；② 桌面 `@media (hover: hover)` 漏掉了 `.step-toggle:hover` 和 `button.template-card:hover`，且选中模板卡缺少与食材卡统一的 `#f2f8f4` 浅绿底和 `✓` 角标；③ `+ 可选加餐` 边框与前四步完全一致，未弱化可选权重——`.plate-box` 改用 `grid-template-rows: auto 1fr auto; min-width: 0;`，`.plate-portion` 调为 `font-size: 11.5px; line-height: 1.4;`，首格增粗左色条至 `border-left-width: 4px;` 呼应“半盘”；在 `@media (hover: hover) and (pointer: fine)` 补加 `.step-toggle:hover { background: #f7faf5; }` 与 `button.template-card:hover { border-color: var(--green); background: #f8fbf7; }`；为 `button.template-card` 增设 `position: relative; transition: border-color 140ms ease, background 140ms ease, box-shadow 140ms ease;`（`prefers-reduced-motion: reduce` 已有通配归零），`[aria-pressed="true"]` 补 `background: #f2f8f4; border-color: var(--green-action);` 及右上 `22px` 绿色 `✓` 角标；为 `[data-step="snack"]:not(.is-complete)` 设 `border-style: dashed; background: #fcfdf9;`，其 `.step-number` 改为 `background: #eef2eb; color: #4d5a50;`（对比度 6.41:1）——餐盘底部文字严齐，全站选中/悬停反馈语言统一，主线四步与可选加餐主次分明。

12. 〔低·页脚半截分割线、链接断词与 720px 断点冲突〕`.source-note`、`@media (max-width: 720px)`（page-index.html（page-index.html）、L1140（page-index.html））——见 desktop-1-initial.png（desktop-1-initial.png）、desktop-4-nhc.png（desktop-4-nhc.png） 底部：① `.source-note` 同时设 `max-width: 82ch;` 与 `border-top`，导致页脚细线只画半屏就戛然而止；② `GitHub / Zenine/food-pool` 在连字符处被硬拆成 `food-` 与 `pool` 两行；③ `min-width: 720px`（L1060（page-index.html））与 `max-width: 720px`（L1140（page-index.html））在正好 `720px` 宽度同时命中，产生混杂样式——将 `.source-note` 改为 `width: 100%; max-width: none; padding: 0 max(2px, calc(100% - 82ch)) 0 2px;`（正文保持 82ch 舒适行宽的同时让 `border-top` 贯通全宽），`.source-note + .source-note` 设 `margin-top: -6px; padding-bottom: 8px;`，`.source-note a` 增加 `white-space: nowrap;`；将 L1140（page-index.html） 改为 `@media (max-width: 719px)`——页脚收尾利落不断线，仓库链接不断词，720px 平板/横屏视口彻底消除断点冲突。

## 处理结果（2026-12-17）

### 文字部分

1. 核桃仁标签改“坚果约 10g / 天”，备注、加餐说明、页脚统一为每天约 10g（2–3 个核桃仁）。
2. 餐盘蔬菜格改“午晚每餐约 2 拳（生重约 250g）”。
3. 瘦牛肉去掉每周 1 次限制，改四季；备注和分析改为选瘦肉、避开肥牛和重油汤底；“中”级标签不变。
4. 荞麦面、土豆、虾、鸭肉、香菇、金针菇、杏鲍菇、海鲜菇改四季，莴笋改春秋；鸭肉分析按建议改写。
5. 茄子名称改“茄子”，备注改“优先蒸熟后凉拌”。
6. “去皮鸡肉”改“鸡胸肉”（名称与 alt），备注按建议改，id 不变。
7. 毛豆备注按建议改为鲜大豆类说法。
8. 南瓜备注区分贝贝/板栗南瓜与普通老南瓜。
9. 红薯改“优先蒸或煮”；主食软烂提示改为“粒粒分明，少喝熬烂的白粥”。
10. 食材卡与页脚删去“食物交换份”及“优先/可用”字样，虾、鱼备注按建议改。
11. 蔬菜类标签不再用橙色降级样式（`priorityClass` 只对“中”标橙）；分类名不改。
12. 山药、红薯、紫薯补入“不叠米饭”提示；份量里鸡蛋按“1–2 个”计，餐盘蛋白格同步。
13. 快炒模板改“临出锅前加少许调料翻匀”；汤煮模板改为荞麦面另锅煮熟；凉拌蛋白改“提前煮熟或焯熟，放凉后切好拌入”。
14. 荞麦面改按配料表选荞麦粉为主的挂面；藜麦去掉“训练日”限定。
15. 按用户后续决定：卫健委视图中关于药食同源的说明句删除，README 功能列表对应条目删除；32 种排除名单、生成脚本、测试与 AGENTS.md 规则不变，测试改为断言页面不再出现“药食同源”。
16. 删除轻断食一句。
17. 删去“才生成”“只绑定”“适配原因”等自证句；最终菜谱说明改“按你的选择生成一餐份量与做法”；README 同步。
18. 去皮鸡腿、苹果备注按建议改；荞麦面、毛豆、核桃仁按第 1、7、14 条改写。
19. 随机说明精简为一句；时令说明只留组合分析顶部一处；加餐说明只留在加餐步骤。
20. 去掉“不糊成一锅”；蔬菜做法与蛋白不同时补一句“蔬菜另按××处理，口感更清爽”。
21. 主食全页统一“午餐约 1 拳，晚餐约半拳”；燕麦按干重 30–40g；步骤 1 按建议改。
22. 页脚删去与卡片冲突的食材枚举，改为统一原则。
23. 导语改为“一家人同桌吃，不用另开小灶”，菜谱不再要求拆锅。
24. 快炒模板最终步骤：蔬菜炒熟后倒回蛋白，临出锅前加低钠酱油、蒜或胡椒翻匀；其他模板最终步骤也补齐调味，与模板卡一致。
25. 不改名；蒸后拌模板步骤改为蛋白、蔬菜蒸熟后拌料汁，工具改“蒸锅 + 拌碗”；同分时蔬菜优先用所选模板做法。
26. 菜谱卡标题改“做法步骤”，README 改“简明做法步骤”。
27. 删去“会加分”，改为“当季食材排在前面”。
28. 做法列表只保留一处，补上第 6 种“蒸后拌”。
29. 樱桃备注改为全天水果合计约 1 拳。
30. 热量单位全部改“千卡”；餐盘格统一“每餐/午晚每餐”。
31. 删去“当前选择”“照着做”“已生成”和适配原因；少油改法并入“少油要点”；去掉“家人：”“减脂者：”前缀；同做法菜名合并为“少油快炒：瘦猪肉 + 芹菜、木耳（配小米 / 二米饭）”。做法示意图说明只写模板名，执行区去掉重复的“模板”格（与 AGY 建议不同：避免工具、耗时在示意图和执行区重复出现）。
32. 组合分析精简为缺项/特殊食材提醒 + 进餐顺序 + 调味做法 + 主食与晚餐三条通用提示。
33. 初始态三处说明按建议改写，不再重复。
34. 时令改紧凑写法：四季显示“全年”，其余如“秋冬”“春夏秋”，用中点接在备注后。
35. 页脚改为“日常参考”一段；免责句保留，“本文”改“本页”。
36. 品牌行、视图按钮、导语、“蔬菜 / 菌藻”、“选好了，去选做法”、卫健委导语及“做菜要点”“翻车补救”“偶尔换换口味”“可与糙米轮换”“可替代白米饭”等按建议改，步骤去掉“按××处理：”。
37. 荞麦面、毛豆、鸭肉备注去掉开头食材名；README 食材池改写，“≥5 套”移到数据来源节。

### 视觉部分

1. 桌面组合分析去掉 `scrollbar-gutter`，细滚动条加上下滚动阴影提示，餐盘与分析列表收紧。
2. 手机首屏：Hero、标题（单行 26px）、时令按钮（360px 以上 6 列一行）、随机卡、进度条、食材卡图区整体压缩。
3. 菜谱卡：去掉食材图双重底色，浅底统一 #f4f7f1，执行区白底细分隔，标题 19px（手机 17px），标签 13px 加粗，执行区 720px 以上 3 列，步骤放浅绿框、编号实心绿。
4. 卫健委视图：Hero 收成单行标题并隐藏导语，桌面内容限宽 920px 居中，菜品加浅色卡片底，手机地区/季节按钮 4 列对齐，560px 以下餐次单列。
5. 桌面进度条移入左栏与右栏顶部齐平，组合分析占右栏第 3–4 行，视图切换收窄到 360px。
6. 食材卡标签缩小，来源标签改描边，时令标签调柔，卡片加细阴影，食材名 15.5px。
7. 进度条连接线改为左右各留 5px（手机同步），当前步骤加浅绿底和加粗光环。
8. 标题字体栈去掉 SimSun，桌面字号改 clamp(32px, 3.6vw, 46px)，导语与标题拉开间距。
9. 搜索空态通栏居中，计数改胶囊，聚焦环加强，清除按钮改灰色叉号。
10. 时令按钮 13.5px；当季提示改实线浅边框、琥珀色圆点，选中时圆点加描边。
11. 餐盘格底部对齐，首格左色条 4px；补步骤与模板卡悬停；模板卡选中加浅绿底和 ✓；可选加餐改虚线弱化。
12. 页脚分割线贯通全宽、仓库链接不断词；`max-width: 720px` 断点改 719px。
