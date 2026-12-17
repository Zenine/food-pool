import json
import re
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SITE_ROOT = ROOT / "site"
FOOD_POOL_PAGE = SITE_ROOT / "index.html"
WORKFLOW = ROOT / ".github" / "workflows" / "pages.yml"


NHC_DATA_FILE = FOOD_POOL_PAGE.parent / "nhc-data.js"
NHC_BUILD_SCRIPT = ROOT / "scripts" / "build_food_pool_nhc.py"
NHC_SOURCE_DIR = ROOT / "data" / "nhc-2024"

# 原手挑食材中保留的 66 种（2026-12-17 删去 7 种、三色藜麦并入藜麦）
ORIGINAL_FOOD_IDS = [
    "sweet-potato", "purple-sweet-potato", "quinoa", "oats", "brown-rice", "millet-rice",
    "soba", "corn", "potato", "taro", "lotus-root", "yam", "pumpkin", "black-rice",
    "shrimp", "fish", "chicken", "chicken-leg", "egg", "tofu", "dried-tofu",
    "tofu-skin", "edamame", "lean-pork", "lean-beef", "skinless-duck", "lean-lamb", "shellfish",
    "spinach", "lettuce", "water-spinach", "chrysanthemum", "youmaicai", "bok-choy", "chinese-broccoli",
    "broccoli", "cauliflower", "cabbage", "purple-cabbage", "napa", "shiitake", "mushroom", "wood-ear",
    "oyster-mushroom", "enoki", "king-oyster", "shimeji", "cucumber", "tomato", "celery", "winter-melon",
    "zucchini", "radish", "carrot", "bitter-melon", "loofah", "celtuce", "eggplant", "pepper", "kelp",
    "nori", "apple", "cherry", "strawberry", "grapefruit", "walnut",
]
REMOVED_FOOD_IDS = {
    "mixed-grain-bun": "杂粮馒头", "whole-wheat-pasta": "全麦意面", "beans": "豆类主食", "crayfish": "小龙虾",
    "wakame": "裙带菜", "blueberry": "蓝莓", "almond": "杏仁", "tricolor-quinoa": "三色藜麦",
}
# 在 84 套卫健委食谱中出现 ≥5 套的食材（荞麦面粉并入原有荞麦面，不单列）
NHC_POOL_NAMES = {
    "全麦面粉", "大米", "玉米面粉", "米粉", "绿豆", "芡实", "薏苡仁", "赤小豆", "面粉", "黄豆",
    "牛奶", "猪排骨", "腐竹", "虾仁", "虾皮", "豆浆", "酸奶", "鲫鱼", "冬笋", "四季豆",
    "尖椒", "油菜", "洋葱", "白菜", "绿豆芽", "荷兰豆", "豆角", "韭菜", "香菜", "黄豆芽",
    "大枣", "橙子", "猕猴桃", "莲子",
}

# 药食同源材料：一律不进食材池和食谱显示（项目约定排除的 32 种）
BANNED_MEDICINAL_FOODS = [
    "八角茴香", "决明子", "小茴香", "当归", "枳椇子", "桂花", "桑叶", "桔梗", "槐花", "橘皮",
    "火麻仁", "玉竹", "玫瑰", "甜杏仁", "白茅根", "百合", "砂仁", "紫苏籽", "罗汉果", "肉桂",
    "花椒", "茯苓", "荷叶", "莱菔子", "菊花", "蒲公英", "郁李仁", "酸枣仁", "黄精", "黄芪",
    "黄菊花", "黑胡椒",
]
NOT_THE_MATERIAL = ["桂花鱼"]  # 菜名含“桂花”二字，实为鱼


def run_food_pool_probe(probe: str) -> dict:
    html = FOOD_POOL_PAGE.read_text(encoding="utf-8")
    script_match = re.search(r"<script>\n(?P<script>[\s\S]*?)\n  </script>", html)
    assert script_match is not None, "Food Pool 页面应包含内联脚本"

    script = script_match.group("script")
    event_setup_marker = "    document.querySelector('[data-action=\"random\"]')"
    assert event_setup_marker in script, "测试探针需要能截取纯函数定义区"
    definitions = script[: script.index(event_setup_marker)]
    if NHC_DATA_FILE.exists():
        definitions = NHC_DATA_FILE.read_text(encoding="utf-8") + "\n" + definitions

    node_program = f"""
const vm = require("vm");
const definitions = {json.dumps(definitions)};
const probe = {json.dumps(probe)};
const result = vm.runInNewContext(`${{definitions}}\n${{probe}}`, {{}});
console.log(JSON.stringify(result));
"""
    completed = subprocess.run(
        ["node", "-"],
        input=node_program,
        check=True,
        capture_output=True,
        text=True,
    )
    return json.loads(completed.stdout)


def test_food_pool_page_is_published_from_site_only() -> None:
    assert FOOD_POOL_PAGE.exists(), "选餐器页面应在 site/index.html 供 GitHub Pages 发布"

    html = FOOD_POOL_PAGE.read_text(encoding="utf-8")

    required_fragments = [
        "<title>食养选餐器 · 减脂家常餐搭配</title>",
        "recipe-combo-image",
        "renderRecipeCard",
        "menuTitle",
        "dishGroups",
        "final-recipes",
        "最终菜谱",
        "少油要点",
        "做法步骤",
    ]
    for fragment in required_fragments:
        assert fragment in html, f"公开 food-pool 页面缺少片段：{fragment}"

    assert "成品菜谱示意图" not in html, "推荐区不能再使用容易误导的抽象成品示意图"
    assert "const RECIPES" not in html, "最终菜谱已改为按当前选择动态生成，不应继续保留旧的静态菜谱池"


def test_food_pool_uses_chinese_home_kitchen_food_pool() -> None:
    html = FOOD_POOL_PAGE.read_text(encoding="utf-8")

    retained_foods = ["藜麦", "西葫芦"]
    for food in retained_foods:
        assert food in html, f"用户指定保留的食材不应移除：{food}"

    common_foods = [
        "小米 / 二米饭",
        "去皮鸡腿",
        "豆皮 / 千张",
        "花甲 / 蛤蜊",
        "空心菜",
        "茼蒿",
        "芹菜",
        "木耳",
        "平菇",
        "白萝卜",
        "胡萝卜",
        "苦瓜",
        "丝瓜",
        "莴笋",
    ]
    for food in common_foods:
        assert food in html, f"Food Pool 应补充中国家常常见食材：{food}"

    uncommon_foods = ["无糖希腊酸奶", "乳清蛋白", "三文鱼", "金枪鱼", "火鸡肉"]
    for food in uncommon_foods:
        assert food not in html, f"Food Pool 默认池不应保留中国家常不常见项：{food}"

    assert "荞麦粉为主" in html
    assert "荞麦面半份" not in html


def test_food_pool_diabetes_friendly_food_notes_and_meal_guidance() -> None:
    html = FOOD_POOL_PAGE.read_text(encoding="utf-8")

    updated_note_fragments = [
        "纯燕麦片水煮（非速溶甜麦片）",
        "半根左右",
        "不叠米饭",
        "午餐约 1 拳、晚餐约半拳",
        "优先蒸或煮",
        "蒸煮后放凉更稳",
        "避免油炸",
        "2-3 个小芋头内",
        "淀粉类蔬菜，清炒或凉拌",
        "贝贝/板栗南瓜可替代主食",
        "少精白面粉的挂面",
        "比鸡胸肉更嫩",
        "不卤肉、不红烧糖汁",
    ]
    for fragment in updated_note_fragments:
        assert fragment in html, f"Food Pool 应更新食材备注：{fragment}"

    meal_guidance_fragments = [
        "进餐顺序：先吃蔬菜，再吃蛋白，最后吃主食。",
        "主食尽量粒粒分明",
        "调味少糖、少勾芡",
        "清蒸、白灼、汤煮、凉拌、少油快炒或蒸后拌",
        "晚餐七八分饱",
    ]
    for fragment in meal_guidance_fragments:
        assert fragment in html, f"组合分析或做法模板应提示控糖友好做法：{fragment}"


def test_food_pool_source_note_is_plain_daily_reference() -> None:
    html = FOOD_POOL_PAGE.read_text(encoding="utf-8")

    assert "日常参考：午晚餐半盘蔬菜" in html
    assert "水果约 1 拳 / 天，坚果约 10g / 天" in html
    assert "本页只做日常执行参考，不能替代营养师建议。" in html
    for fragment in ["轻断食", "食物交换份", "低 GI 水果包括", "少选白面条、白馒头和包子"]:
        assert fragment not in html, f"页脚不应再保留旧说法：{fragment}"
    for food in ["明虾 / 河虾", "鱼类（鲈鱼 / 草鱼）", "南 / 北豆腐", "瘦牛肉片"]:
        assert food in html


def test_food_pool_expands_meat_variety_without_turkey() -> None:
    html = FOOD_POOL_PAGE.read_text(encoding="utf-8")

    added_proteins = [
        "去皮鸭肉",
        "羊里脊 / 羊腿瘦肉",
    ]
    for food in added_proteins:
        assert food in html, f"想肉区应补充用户认可的变化项：{food}"

    guidance_fragments = [
        "只选去皮瘦肉",
        "白萝卜清炖后撇油",
    ]
    for fragment in guidance_fragments:
        assert fragment in html, f"新增肉类变化项应带有频率和少油提醒：{fragment}"

    assert "turkey" not in html
    assert "火鸡" not in html


def test_food_pool_corrects_requested_food_images_and_edamame_label() -> None:
    html = FOOD_POOL_PAGE.read_text(encoding="utf-8")

    expected_image_keys = [
        "millet-rice",
        "taro",
        "lotus-root",
        "chicken-leg",
        "tofu-skin",
        "water-spinach",
        "youmaicai",
        "wood-ear",
        "oyster-mushroom",
        "radish",
        "carrot",
        "bitter-melon",
        "loofah",
        "celtuce",
    ]
    for key in expected_image_keys:
        assert key in html, f"应为用户点名的食材配置专用图片 key：{key}"

    wrong_image_reuses = [
        '"millet-rice": "https://upload.wikimedia.org/wikipedia/commons/d/d1/Reis_-_Sorte_C_voll.jpg"',
        '"mixed-grain-bun": "https://upload.wikimedia.org/wikipedia/commons/thumb/d/df/Rolled_Oats.jpg',
        '"chicken-leg": "https://commons.wikimedia.org/wiki/Special:FilePath/Raw%20chicken%20slices.jpg',
        '"tofu-skin": "https://commons.wikimedia.org/wiki/Special:FilePath/1%20bowl%20of%20100g%20Kaiyang-flavor%20dried%20tofu.jpg',
        '"water-spinach": "https://commons.wikimedia.org/wiki/Special:FilePath/Spinach%20leaves.jpg',
        'celery: "https://upload.wikimedia.org/wikipedia/commons/thumb/d/da/Iceberg_lettuce_in_SB.jpg',
        '"wood-ear": "https://upload.wikimedia.org/wikipedia/commons/0/01/ChampignonMushroom.jpg"',
        'radish: "https://upload.wikimedia.org/wikipedia/commons/thumb/d/d2/Benincasa_hispida_compose.jpg',
        'carrot: "https://upload.wikimedia.org/wikipedia/commons/thumb/8/85/Green-Yellow-Red-Pepper-2009.jpg',
        '"bitter-melon": "https://upload.wikimedia.org/wikipedia/commons/thumb/9/96/ARS_cucumber.jpg',
        'loofah: "https://upload.wikimedia.org/wikipedia/commons/thumb/9/96/ARS_cucumber.jpg',
        'celtuce: "https://upload.wikimedia.org/wikipedia/commons/thumb/d/da/Iceberg_lettuce_in_SB.jpg',
    ]
    for wrong_image in wrong_image_reuses:
        assert wrong_image not in html, f"不能继续复用明显不匹配的图片：{wrong_image}"

    assert "毛豆属于豆类蛋白" not in html
    assert "鲜大豆类，蛋白高但也含少量植物油脂和碳水" in html


def test_food_pool_uses_better_requested_ingredient_images() -> None:
    html = FOOD_POOL_PAGE.read_text(encoding="utf-8")

    requested_image_fragments = [
        "assets/food/potato.",
        "assets/food/taro.",
        "assets/food/lotus-root.",
        "assets/food/shrimp.",
        "assets/food/tofu-skin.",
        "assets/food/chicken.",
        "assets/food/spinach.",
        "assets/food/wood-ear.",
        "assets/food/oyster-mushroom.",
        "assets/food/celery.",
        "assets/food/chrysanthemum.",
        "assets/food/winter-melon.",
        "assets/food/bitter-melon.",
        "assets/food/loofah.",
    ]
    for fragment in requested_image_fragments:
        assert fragment in html, f"用户点名优化的食材图片应换成更贴近厨房食材的图源：{fragment}"


def test_food_pool_food_images_are_local_assets() -> None:
    html = FOOD_POOL_PAGE.read_text(encoding="utf-8")
    assert "fonts.googleapis.com" not in html
    assert "fonts.gstatic.com" not in html
    assert "项目开源" in html
    assert "https://github.com/Zenine/food-pool" in html
    assert "nudge" not in html
    assert "不能替代营养师建议" in html
    assert "食材图片已本地化" not in html
    assert "推荐区展示食材组合图" not in html

    image_map = re.search(r"const FOOD_IMAGE_URLS = \{(?P<body>[\s\S]*?)\n    \};", html)
    assert image_map is not None, "Food Pool 应保留食材图片映射"

    body = image_map.group("body")
    remote_hosts = ["upload.wikimedia.org", "commons.wikimedia.org", "wikipedia.org"]
    for host in remote_hosts:
        assert host not in body, f"食材图片不应继续依赖外链域名：{host}"

    local_paths = re.findall(r'"(assets/food/[^"]+\.(?:jpg|jpeg|png|webp|gif|svg))"', body)
    assert len(local_paths) >= 50, "食材池图片应批量拉到本地，而不是只处理少数几张"

    sources = FOOD_POOL_PAGE.parent / "assets" / "food" / "SOURCES.md"
    assert sources.exists(), "本地化图片需要保留来源记录，便于后续追溯和换图"
    sources_text = sources.read_text(encoding="utf-8")

    for relative_path in local_paths:
        asset = FOOD_POOL_PAGE.parent / relative_path
        assert asset.exists(), f"本地食材图片缺失：{relative_path}"
        assert asset.stat().st_size > 1024, f"本地食材图片文件过小，可能下载失败：{relative_path}"
        assert asset.name in sources_text, f"本地食材图片缺少来源记录：{asset.name}"


def test_food_pool_adds_optional_fruit_and_nut_interactions() -> None:
    html = FOOD_POOL_PAGE.read_text(encoding="utf-8")

    interaction_fragments = [
        'data-step="snack"',
        'data-role="snack-grid"',
        '可选加餐：水果 / 坚果',
        'FOODS.snacks',
        'state.snacks',
        'group === "snack"',
        '苹果',
        '樱桃',
        '草莓',
        '柚子',
        '核桃仁',
        'assets/food/apple.webp',
        'assets/food/cherry.webp',
        'assets/food/strawberry.webp',
        'assets/food/grapefruit.webp',
        'assets/food/walnut.webp',
        '正餐外按需选，水果 1 拳 / 天，坚果约 10g / 天。',
    ]
    for fragment in interaction_fragments:
        assert fragment in html, f"Food Pool 应把水果/坚果做成可选加餐交互项：{fragment}"

    result = run_food_pool_probe(
        """
state.snacks = ["apple", "walnut"];
({
  snacks: state.snacks,
  names: selectedNames(state.snacks),
  analysis: buildAnalysis()
});
"""
    )
    assert result["snacks"] == ["apple", "walnut"]
    assert result["names"] == "苹果 + 核桃仁"
    assert any("加餐：苹果 + 核桃仁" in item for item in result["analysis"])


def test_food_pool_final_recipes_are_execution_cards_with_cooking_templates() -> None:
    html = FOOD_POOL_PAGE.read_text(encoding="utf-8")

    execution_card_fragments = [
        "做菜要点",
        "工具",
        "耗时",
        "难度",
        "家人加量",
        "少油要点",
        "翻车补救",
        "templateId",
    ]
    for fragment in execution_card_fragments:
        assert fragment in html, f"最终菜谱卡应像程序员做饭指南一样给出可执行信息：{fragment}"

    template_fragments = [
        "做法模板",
        "COOKING_TEMPLATES",
        "renderCookingTemplates",
        "白灼模板",
        "汤煮模板",
        "少油快炒模板",
        "清蒸模板",
        "凉拌模板",
        "蒸后拌模板",
    ]
    for fragment in template_fragments:
        assert fragment in html, f"页面应提供可复用做法模板：{fragment}"


def test_food_pool_final_recipe_waits_for_template_and_uses_selected_foods() -> None:
    html = FOOD_POOL_PAGE.read_text(encoding="utf-8")

    required_flow_fragments = [
        'data-step="template"',
        'data-role="template-grid"',
        'data-role="state-template"',
        'data-role="summary-template"',
        'templateId: null',
        "selectTemplate",
        "canBuildFinalRecipe",
        "buildFinalRecipe",
        "在上方选好主食、蛋白、蔬菜和做法，这里就会生成菜谱。",
    ]
    for fragment in required_flow_fragments:
        assert fragment in html, f"最终菜谱应等到选完做法模板后再生成：{fragment}"

    assert "recommendRecipes()" not in html, "最终菜谱不应再从预设菜谱里按分数硬推荐"
    assert "scoreRecipe(" not in html, "最终菜谱不应用和当前食材弱相关的打分结果"


def test_food_pool_prescreens_templates_and_splits_final_menu_dishes() -> None:
    result = run_food_pool_probe(
        """
state.carb = "oats";
state.protein = "fish";
state.fibers = ["purple-cabbage", "celtuce"];
state.templateId = "blanch";
const templates = recommendedTemplates().map((template) => template.id);
const recipe = buildFinalRecipe();
({
  templates,
  menuTitle: recipe.menuTitle,
  dishGroups: recipe.dishGroups,
  steps: recipe.steps
});
"""
    )

    assert 1 <= len(result["templates"]) <= 3
    assert "blanch" in result["templates"]
    assert "cold-mix" in result["templates"]
    assert "steam-pan" not in result["templates"], "不匹配的模板应被强制隐藏"
    assert result["menuTitle"] == "白灼鱼类（鲈鱼 / 草鱼） + 凉拌紫甘蓝、莴笋 + 燕麦"
    assert result["dishGroups"] == ["白灼鱼类（鲈鱼 / 草鱼）", "凉拌紫甘蓝、莴笋", "燕麦"]
    assert any("紫甘蓝、莴笋" in step and "凉拌" in step for step in result["steps"])


def test_food_pool_borrows_polished_lovable_layout_patterns() -> None:
    html = FOOD_POOL_PAGE.read_text(encoding="utf-8")

    required_fragments = [
        'class="brand-lockup"',
        '食养选餐器 · 家常减脂搭配',
        'class="hero-title-line"',
        'class="season-options"',
        'data-action="season"',
        'data-role="season-current"',
        'data-season="auto"',
        'data-season="spring"',
        'class="meal-progress"',
        'data-role="progress-carb"',
        'data-role="progress-protein"',
        'data-role="progress-fiber"',
        'data-role="progress-template"',
        "setSeasonFilter",
        "updateProgress",
        "is-current-season",
        "aria-current",
        "自动 · 当前",
    ]
    for fragment in required_fragments:
        assert fragment in html, f"Food Pool 应借鉴 Lovable 版的 Hero、时令按钮组和四步进度：{fragment}"

    assert "<select id=\"seasonFilter\"" not in html, "时令筛选应从下拉框改成更适合移动端的按钮组"


def test_food_pool_random_meal_button_explains_its_effect() -> None:
    html = FOOD_POOL_PAGE.read_text(encoding="utf-8")

    required_fragments = [
        'class="quick-random-card"',
        'aria-label="快捷配餐"',
        '一键随机生成一餐',
        'aria-describedby="random-help"',
        '不知道吃什么？点一下按当季配好一餐。',
    ]
    for fragment in required_fragments:
        assert fragment in html, f"随机配餐入口需要更明确说明按钮作用：{fragment}"


def test_food_pool_auto_season_highlights_current_date_season() -> None:
    html = FOOD_POOL_PAGE.read_text(encoding="utf-8")

    required_fragments = [
        'seasonFilter: "auto"',
        "const currentSeason = getCurrentSeason();",
        'button.classList.toggle("is-current-season", current)',
        'button.setAttribute("aria-current", "date")',
        '自动 · 当前',
    ]
    for fragment in required_fragments:
        assert fragment in html, f"自动时令应读取当前日期并高亮当前季节按钮：{fragment}"

    result = run_food_pool_probe(
        """
const RealDate = Date;
Date = class extends RealDate {
  constructor(...args) {
    if (args.length === 0) return new RealDate(2026, 4, 21);
    return new RealDate(...args);
  }
  static now() { return new RealDate(2026, 4, 21).getTime(); }
};
state.seasonFilter = "auto";
({ active: activeSeason(), current: getCurrentSeason() });
"""
    )
    assert result == {"active": "spring", "current": "spring"}


def test_food_pool_mobile_recipe_cards_stack_cleanly() -> None:
    html = FOOD_POOL_PAGE.read_text(encoding="utf-8")

    assert "@media (max-width: 720px)" not in html, "720px 断点改为 719px，避免与 min-width: 720px 同时命中"
    start = html.index("@media (max-width: 719px)")
    depth, pos = 0, html.index("{", start)
    for pos in range(pos, len(html)):
        depth += {"{": 1, "}": -1}.get(html[pos], 0)
        if depth == 0:
            break
    block = html[start : pos + 1]
    assert re.search(r"\.recipe-card\s*{\s*grid-template-columns:\s*1fr;", block)
    assert re.search(r"\.recipe-combo-image\s*{[\s\S]*?grid-template-columns:\s*repeat\(var\(--combo-count", block)


def test_food_pool_plate_shows_hand_portion_guidance() -> None:
    html = FOOD_POOL_PAGE.read_text(encoding="utf-8")

    required_fragments = [
        'class="plate-portion"',
        '半盘蔬菜 / 菌藻',
        '午晚每餐约 2 拳（生重约 250g）',
        '每餐约 1 掌心（鸡蛋 1–2 个）',
        '午餐约 1 拳，晚餐约半拳',
    ]
    for fragment in required_fragments:
        assert fragment in html, f"减脂餐盘应直接标注拳头/掌心份量：{fragment}"


def test_food_pool_final_recipe_does_not_sit_under_sticky_analysis_panel() -> None:
    html = FOOD_POOL_PAGE.read_text(encoding="utf-8")

    desktop_media = re.search(r"@media \(min-width: 1040px\) \{(?P<body>[\s\S]*?)\n    \}", html)
    assert desktop_media is not None, "桌面布局应有专门的 1040px 断点"

    body = desktop_media.group("body")
    assert 'class="main-column"' in html, "四步选择与最终菜谱应包在同一个左列容器中，避免右侧分析面板撑出空白"
    assert re.search(r"\.main-column\s*\{[\s\S]*?display:\s*grid;", html), "左列容器应自己管理四步选择与最终菜谱的垂直间距"
    assert re.search(r"\.main-column\s*\{[\s\S]*?grid-column:\s*1\s*/\s*2;", body), "桌面端四步选择和最终菜谱应共同留在左列"
    assert re.search(
        r"\.recipe-catalog\s*\{[\s\S]*?grid-column:\s*1\s*/\s*2;",
        body,
    ), "桌面端最终菜谱应留在左列，避免被右侧 sticky 组合分析盖住"
    assert html.index('class="main-column"') < html.index('class="recipe-catalog"') < html.index('class="result-panel"'), "最终菜谱应紧跟四步选择，不再被右侧组合分析的高度隔开"
    assert re.search(r"\.result-panel\s*\{[\s\S]*?position:\s*sticky;", body)


def test_pages_workflow_publishes_only_site_directory() -> None:
    assert WORKFLOW.exists(), "需要 GitHub Pages Actions workflow"

    workflow = WORKFLOW.read_text(encoding="utf-8")

    required_fragments = [
        "actions/configure-pages",
        "actions/upload-pages-artifact",
        "actions/deploy-pages",
        "path: site",
        "pages: write",
        "id-token: write",
    ]
    for fragment in required_fragments:
        assert fragment in workflow, f"Pages workflow 缺少片段：{fragment}"

    assert "path: docs" not in workflow, "不能发布整个 docs/ 目录，避免扩大公开面"


def test_pages_workflow_runs_site_tests_before_deploy() -> None:
    workflow = WORKFLOW.read_text(encoding="utf-8")

    test_command = "pytest tests -q"
    assert test_command in workflow, "Pages workflow 部署前应跑站点测试"
    assert workflow.index(test_command) < workflow.index("actions/upload-pages-artifact"), (
        "站点测试应在上传产物之前"
    )
    assert "needs: test" in workflow, "deploy job 应依赖测试 job"


def test_pages_workflow_uses_node24_ready_actions() -> None:
    assert WORKFLOW.exists(), "需要 GitHub Pages Actions workflow"

    workflow = WORKFLOW.read_text(encoding="utf-8")

    required_action_versions = {
        "actions/checkout@v6": "checkout v6 使用 Node.js 24 runtime",
        "actions/configure-pages@v6": "configure-pages v6 使用 Node.js 24 runtime",
        "actions/upload-pages-artifact@v5": "upload-pages-artifact v5 间接使用 Node.js 24 的 upload-artifact",
        "actions/deploy-pages@v5": "deploy-pages v5 使用 Node.js 24 runtime",
    }
    for action, reason in required_action_versions.items():
        assert action in workflow, f"Pages workflow 应升级到 {action} 以消除 Node.js 20 弃用警告：{reason}"

    deprecated_action_versions = [
        "actions/checkout@v4",
        "actions/configure-pages@v5",
        "actions/upload-pages-artifact@v3",
        "actions/deploy-pages@v4",
    ]
    for action in deprecated_action_versions:
        assert action not in workflow, f"Pages workflow 不应继续使用会触发 Node.js 20 弃用警告的 {action}"


def test_public_page_has_no_personal_or_private_markers() -> None:
    html = FOOD_POOL_PAGE.read_text(encoding="utf-8")
    assert "noindex" not in html, "公开项目允许搜索引擎收录"
    for word in ["本人", "医院", "肝脏", "nudge", "Zenine/nudge"]:
        assert word not in html, f"公开页面不应出现个人化或私有项目字样：{word}"



def strip_not_the_material(text: str) -> str:
    for word in NOT_THE_MATERIAL:
        text = text.replace(word, "")
    return text


def test_nhc_data_has_all_84_recipes_by_region_season_kcal() -> None:
    assert NHC_DATA_FILE.exists(), "应由 scripts/build_food_pool_nhc.py 生成 site/nhc-data.js"
    result = run_food_pool_probe(
        """
({
  count: NHC_DATA.recipes.length,
  keys: NHC_DATA.recipes.map((r) => [r.region, r.season, r.kcal].join("|")),
  meals: NHC_DATA.recipes.map((r) => r.meals.map((m) => m.meal)),
  oil: NHC_DATA.recipes.map((r) => [r.oil, r.salt]),
  source: NHC_DATA.source
});
"""
    )
    assert result["count"] == 84
    regions = ["东北", "西北", "华北", "华东", "华中", "西南", "华南"]
    seasons = ["spring", "summer", "autumn", "winter"]
    expected = {f"{r}|{s}|{k}" for r in regions for s in seasons for k in (1200, 1400, 1600)}
    assert set(result["keys"]) == expected and len(result["keys"]) == 84
    for meals in result["meals"]:
        assert {"早餐", "中餐", "晚餐"} <= set(meals), "每份食谱都应有早餐、中餐、晚餐"
        assert set(meals) <= {"早餐", "加餐", "中餐", "晚餐"}
    for oil, salt in result["oil"]:
        assert oil.endswith("g") and salt.endswith("g"), "每份食谱都应带全天植物油、盐用量"
    assert "nhc.gov.cn" in result["source"]["url"]


def test_nhc_view_defaults_to_east_china_current_season_1600() -> None:
    html = FOOD_POOL_PAGE.read_text(encoding="utf-8")
    assert '<script src="nhc-data.js"></script>' in html
    for fragment in ["卫健委食谱", 'data-role="nhc-view"', 'data-role="nhc-region"', 'data-role="nhc-kcal"']:
        assert fragment in html, f"页面缺少卫健委食谱视图片段：{fragment}"

    result = run_food_pool_probe(
        """
const RealDate = Date;
Date = class extends RealDate {
  constructor(...args) {
    if (args.length === 0) return new RealDate(2026, 11, 17);
    return new RealDate(...args);
  }
  static now() { return new RealDate(2026, 11, 17).getTime(); }
};
const initial = defaultNhcFilter();
const shown = filteredNhcRecipes(initial);
({ initial, shown: shown.map((r) => [r.region, r.season, r.kcal]) });
"""
    )
    assert result["initial"] == {"region": "华东", "season": "winter", "kcal": 1600}
    assert result["shown"] == [["华东", "winter", 1600]]


def test_nhc_recipe_html_shows_meals_dishes_and_oil_salt() -> None:
    result = run_food_pool_probe(
        """
const recipe = filteredNhcRecipes({ region: "华东", season: "spring", kcal: 1600 })[0];
({ html: nhcRecipeHtml(recipe) });
"""
    )
    html = result["html"]
    for fragment in ["早餐", "加餐", "中餐", "晚餐", "全天植物油", "盐", "水炒蛋", "鸡蛋50g"]:
        assert fragment in html, f"卫健委食谱卡片应展示：{fragment}"


def test_medicinal_food_materials_never_appear_in_pool_or_recipes() -> None:
    result = run_food_pool_probe(
        """
const recipeHtml = NHC_DATA.recipes.map((r) => nhcRecipeHtml(r)).join("\\n");
({
  poolNames: [...allFoods, ...(FOODS.seasonings || [])].map((f) => f.name + " " + f.alt),
  recipeHtml
});
"""
    )
    pool_text = strip_not_the_material(" ".join(result["poolNames"]))
    recipe_text = strip_not_the_material(result["recipeHtml"])
    data_text = strip_not_the_material(NHC_DATA_FILE.read_text(encoding="utf-8"))
    for word in BANNED_MEDICINAL_FOODS:
        assert word not in pool_text, f"药食同源材料不应进食材池：{word}"
        assert word not in recipe_text, f"药食同源材料不应出现在食谱显示里：{word}"
        assert word not in data_text, f"药食同源材料不应出现在生成数据里：{word}"


def test_nhc_foods_are_merged_with_source_label_and_original_foods_remain() -> None:
    result = run_food_pool_probe(
        """
const groups = {
  carbs: FOODS.carbs, proteins: FOODS.proteins, fibers: FOODS.fibers, snacks: FOODS.snacks
};
({
  presentIds: allFoods.map((f) => f.id),
  newFoods: allFoods.filter((f) => f.id.startsWith("nhc-")).map((f) => ({ id: f.id, name: f.name, source: f.source, seasonal: f.seasonal })),
  names: allFoods.map((f) => f.name),
  hasSeasonings: "seasonings" in FOODS,
  groupSizes: Object.fromEntries(Object.entries(groups).map(([k, v]) => [k, v.length]))
});
"""
    )
    assert len(ORIGINAL_FOOD_IDS) == 66
    assert set(ORIGINAL_FOOD_IDS) <= set(result["presentIds"]), "保留的原有 66 种食材必须仍在"
    original = [i for i in result["presentIds"] if not i.startswith("nhc-")]
    assert sorted(original) == sorted(ORIGINAL_FOOD_IDS), "原有食材只保留这 66 种"
    assert {f["name"] for f in result["newFoods"]} == NHC_POOL_NAMES, "卫健委食材按 84 套食谱出现 ≥5 套入选"
    assert len(result["newFoods"]) == 34
    assert len(set(result["names"])) == len(result["names"]), "同名食材应合并，不能重复出现"
    for food in result["newFoods"]:
        assert food["source"] == "卫健委指南 2024", f"新食材应标注来源：{food['name']}"
    assert result["hasSeasonings"] is False, "调味与油不再进食材池"
    for key in ("carbs", "proteins", "fibers", "snacks"):
        assert result["groupSizes"][key] > 0


def test_nhc_data_has_no_tiers_or_seasonings() -> None:
    data = NHC_DATA_FILE.read_text(encoding="utf-8")
    assert '"tier"' not in data, "食材池不再分层"
    assert '"seasonings"' not in data, "调味与油不再输出到食材池"
    assert '"eastCount"' not in data
    assert "荞麦面粉" not in re.search(r'"foods": \{[\s\S]*', data).group(0), "荞麦面粉并入荞麦面"


def test_build_script_counts_recipe_sets_across_all_regions() -> None:
    import importlib.util

    spec = importlib.util.spec_from_file_location("build_nhc", NHC_BUILD_SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert module.EXISTING_ALIASES.get("荞麦面粉") == "soba"
    dish = lambda name, *raws: {"name": name, "items": [{"raw": r} for r in raws]}
    recipes = [
        {"region": "东北", "meals": [{"dishes": [dish("炒青菜", "油菜"), dish("油菜汤", "油菜")]}]},
        {"region": "华南", "meals": [{"dishes": [dish("苹果", ""), dish("牛奶", "")]}]},
        {"region": "华南", "meals": [{"dishes": [dish("纯牛奶", "")]}]},
    ]
    counts = module.recipe_counts(recipes)
    assert counts["油菜"] == 1, "同一套食谱里出现多次只记 1 次"
    assert counts["苹果"] == 1, "条目无食材名时用菜名计数"
    assert counts["牛奶"] == 2, "菜名也按 canonical 合并写法"
    assert module.POOL_MIN_RECIPES == 5


def test_nhc_new_foods_do_not_carry_disease_related_text() -> None:
    data = NHC_DATA_FILE.read_text(encoding="utf-8")
    for word in ["糖尿病", "痛风", "高尿酸", "禁忌", "不宜", "慎用", "忌"]:
        assert word not in data, f"新增数据不应带疾病相关限量或禁忌文字：{word}"


def test_build_food_pool_nhc_script_is_deterministic() -> None:
    import pytest

    assert NHC_BUILD_SCRIPT.exists(), "应提供 scripts/build_food_pool_nhc.py"
    if not (NHC_SOURCE_DIR / "dl" / "g.pdf").exists():
        pytest.skip("原文 PDF 不在本机临时目录，跳过重生成比对")
    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        first, second = Path(tmp) / "a.js", Path(tmp) / "b.js"
        for out in (first, second):
            subprocess.run(
                ["python3", str(NHC_BUILD_SCRIPT), "--src", str(NHC_SOURCE_DIR), "--out", str(out)],
                check=True, capture_output=True, text=True,
            )
        assert first.read_bytes() == second.read_bytes()
        assert first.read_bytes() == NHC_DATA_FILE.read_bytes(), "nhc-data.js 应与生成脚本输出一致"


def test_food_pool_single_pool_with_search() -> None:
    result = run_food_pool_probe(
        """
({
  ids: allFoods.map((f) => f.id),
  steady: steadyMeals().map((m) => [m[0], m[1], ...m[2]]),
  all: Object.fromEntries(["carbs", "proteins", "fibers", "snacks"].map((g) => [g, filteredFoods(g, "").length])),
  sizes: Object.fromEntries(["carbs", "proteins", "fibers", "snacks"].map((g) => [g, FOODS[g].length])),
  search: filteredFoods("proteins", "虾仁").map((f) => f.name),
  searchNone: filteredFoods("fibers", "不存在的食材xyz")
});
"""
    )
    assert result["all"] == result["sizes"], "不搜索时显示整组食材"
    steady_ids = {i for meal in result["steady"] for i in meal}
    assert steady_ids and steady_ids <= set(result["ids"]), "随机搭配只能用池内食材"
    assert "虾仁" in result["search"]
    assert result["searchNone"] == []


def test_food_pool_has_no_tier_or_seasoning_ui() -> None:
    html = FOOD_POOL_PAGE.read_text(encoding="utf-8")
    assert 'type="search"' in html and 'data-role="food-search"' in html, "页面顶部应有搜索框"
    for fragment in ["seasoning-list", "seasoning-grid", "renderSeasonings", "调味与油", "foodTier",
                     "more-foods", "更多（卫健委指南）", 'createElement("details")', "openMore", "tier"]:
        assert fragment not in html, f"单一食材池不应再保留分层或调味区块：{fragment}"


def test_removed_original_foods_are_fully_cleaned() -> None:
    html = FOOD_POOL_PAGE.read_text(encoding="utf-8")
    sources = (SITE_ROOT / "assets" / "food" / "SOURCES.md").read_text(encoding="utf-8")
    for food_id, name in REMOVED_FOOD_IDS.items():
        assert f'"{food_id}"' not in html and f" {food_id}:" not in html, f"页面不应再引用：{food_id}"
        assert name not in html, f"页面不应再出现：{name}"
        assert not (SITE_ROOT / "assets" / "food" / f"{food_id}.webp").exists(), f"图片应删除：{food_id}"
        assert f"{food_id}.webp" not in sources


# ---- 界面美化（2026-12-17 AGY 建议落地）的静态断言 ----

def page_css() -> str:
    html = FOOD_POOL_PAGE.read_text(encoding="utf-8")
    match = re.search(r"<style>(?P<css>[\s\S]*?)</style>", html)
    assert match is not None, "页面应包含内联样式"
    return match.group("css")


def media_blocks(css: str, query: str) -> list[str]:
    """返回所有以 @media <query> 开头的块的内部文本。"""
    blocks = []
    start = css.find(f"@media {query}")
    while start != -1:
        pos = css.index("{", start)
        depth = 0
        for end in range(pos, len(css)):
            depth += {"{": 1, "}": -1}.get(css[end], 0)
            if depth == 0:
                break
        blocks.append(css[pos + 1 : end])
        start = css.find(f"@media {query}", end)
    return blocks


def top_level_css(css: str) -> str:
    """去掉所有 @media 块，只留基础规则。"""
    for query in set(re.findall(r"@media ([^{]+?) \{", css)):
        for block in media_blocks(css, query):
            css = css.replace(block, "")
    return css


def rule_body(css: str, selector: str) -> str | None:
    """返回最后一条选择器列表包含 selector 的规则体。"""
    found = None
    for match in re.finditer(r"([^{}]+)\{([^{}]*)\}", css):
        selectors = [s.strip() for s in match.group(1).split(",")]
        if selector in selectors:
            found = match.group(2)
    return found


def test_beautify_has_focus_visible_rule() -> None:
    css = page_css()
    assert re.search(r":focus-visible[^{]*\{[^}]*outline:\s*2px solid", css), "可点元素应有统一的 :focus-visible 焦点框"


def test_beautify_reduced_motion_turns_off_animation() -> None:
    blocks = media_blocks(page_css(), "(prefers-reduced-motion: reduce)")
    assert blocks, "应有 prefers-reduced-motion: reduce 媒体查询"
    body = "".join(blocks)
    assert "transition-duration: 0.01ms !important" in body
    assert "animation-duration: 0.01ms !important" in body
    assert "transform: none !important" in body


def test_beautify_hover_only_on_fine_pointer() -> None:
    css = page_css()
    hover_css = "".join(media_blocks(css, "(hover: hover) and (pointer: fine)"))
    outside = css
    for block in media_blocks(css, "(hover: hover) and (pointer: fine)"):
        outside = outside.replace(block, "")
    assert ".food-card:hover" in hover_css
    assert ":hover" not in outside, "悬停样式应只在可悬停的精确指针设备上生效"


def test_beautify_nhc_source_link_is_styled() -> None:
    body = rule_body(top_level_css(page_css()), ".nhc-source a")
    assert body is not None and re.search(r"(?<![-\w])color:\s*(#|var\()", body), "卫健委原文链接应有站内配色，不能是浏览器默认蓝"


def test_beautify_template_match_beats_template_card_p() -> None:
    css = page_css()
    body = rule_body(css, ".template-card .template-match")
    assert body is not None, ".template-match 需用 .template-card .template-match 提高权重，才能覆盖 .template-card p 的灰色"
    assert re.search(r"(?<![-\w])color:\s*(#|var\()", body)


def test_beautify_food_grid_two_columns_on_phones() -> None:
    css = page_css()
    for block in media_blocks(css, "(max-width: 480px)"):
        food_grid = rule_body(block, ".food-grid")
        assert food_grid is None or "1fr;" not in food_grid.replace("minmax(0, 1fr)", ""), "480px 以下不应退回单列"
    narrow = "".join(media_blocks(css, "(max-width: 340px)"))
    assert re.search(r"\.food-grid\s*\{\s*grid-template-columns:\s*1fr;", narrow), "只有 340px 及以下才退回单列"
    assert re.search(r"repeat\(2, minmax\(0, 1fr\)\)", rule_body(top_level_css(css), ".food-grid") or "")


def test_beautify_food_images_are_not_cropped() -> None:
    body = rule_body(top_level_css(page_css()), ".food-card img")
    assert body is not None and "object-fit: contain" in body


def test_beautify_typography_weights_and_line_height() -> None:
    css = page_css()
    assert not re.search(r"font-weight:\s*(800|900)", css), "小字与标题不再用 800/900 字重"
    h1 = rule_body(top_level_css(css), "h1")
    assert h1 is not None
    line_height = float(re.search(r"line-height:\s*([\d.]+)", h1).group(1))
    assert line_height >= 1.1, "h1 行高放宽到约 1.14"
    assert "-webkit-font-smoothing: antialiased" in css


def test_beautify_contrast_check_runs_in_verify() -> None:
    verify = (ROOT / "scripts" / "verify.sh").read_text(encoding="utf-8")
    assert "check_contrast.py" in verify
    completed = subprocess.run(
        ["python3", str(ROOT / "scripts" / "check_contrast.py")], capture_output=True, text=True
    )
    assert completed.returncode == 0, completed.stdout + completed.stderr


def test_recipe_combo_image_shows_every_selected_food() -> None:
    result = run_food_pool_probe(
        """
(() => {
  const recipe = { imageFoods: ["shrimp", "spinach", "broccoli", "shiitake", "brown-rice"], imageAlt: "x" };
  const html = recipeComboImageHtml(recipe);
  return { count: recipeImageFoods(recipe).length, imgs: (html.match(/<img /g) || []).length, html };
})()
"""
    )
    assert result["count"] == 5
    assert result["imgs"] == 5
    assert "--combo-count: 5" in result["html"]


def test_recipe_card_shows_cooking_method_illustration() -> None:
    result = run_food_pool_probe(
        """
(() => COOKING_TEMPLATES.map((t) => ({ id: t.id, html: recipeMethodHtml({ templateId: t.id }) })))()
"""
    )
    assert len(result) == 6
    for item in result:
        assert f'src="assets/methods/{item["id"]}.webp"' in item["html"]
        assert "做法示意" in item["html"]
        assert (SITE_ROOT / "assets" / "methods" / f'{item["id"]}.webp').is_file()
    html = FOOD_POOL_PAGE.read_text(encoding="utf-8")
    assert "${recipeMethodHtml(recipe)}" in html
    assert "成品菜谱示意图" not in html


# ---- 文字与视觉第二轮（2026-12-17 AGY 审阅落地） ----

def test_round2_eggplant_and_chicken_names() -> None:
    result = run_food_pool_probe(
        """
({ eggplant: byId["eggplant"].name, chicken: byId["chicken"].name, chickenAlt: byId["chicken"].alt })
"""
    )
    assert "少油" not in result["eggplant"]
    assert result["eggplant"] == "茄子"
    assert result["chicken"] == "鸡胸肉" and result["chickenAlt"] == "鸡胸肉"


def test_round2_nuts_use_10g_per_day() -> None:
    html = FOOD_POOL_PAGE.read_text(encoding="utf-8")
    assert "1 小把 / 周" not in html
    assert "10-15g" not in html
    result = run_food_pool_probe("({ walnut: byId['walnut'] })")
    assert result["walnut"]["priority"] == "坚果约 10g / 天"
    assert "约 10g" in result["walnut"]["note"] and "2–3 个核桃仁" in result["walnut"]["note"]


def test_round2_removed_wording() -> None:
    html = FOOD_POOL_PAGE.read_text(encoding="utf-8")
    for word in ["会加分", "轻断食", "已生成", "当前选择", "照着做", "适配原因", "少油改法", "2-4 步做法",
                 "执行卡", "失败兜底", "蛋白主轴", "低频变化项", "蔬菜 / 高纤维", "Food Pool · 食养选餐器",
                 "完成蔬菜选择", "配餐选餐", "每周 1 次", "SimSun", "不糊成一锅", "按白灼处理："]:
        assert word not in html, f"页面不应再出现：{word}"
    assert "kcal 一日食谱" not in html and "`${kcal}kcal`" not in html, "热量单位用千卡"


def test_round2_kcal_shown_in_qianka() -> None:
    result = run_food_pool_probe(
        """
const recipe = filteredNhcRecipes({ region: "华东", season: "winter", kcal: 1600 })[0];
({ html: nhcRecipeHtml(recipe) });
"""
    )
    assert "1600 千卡" in result["html"]
    assert "kcal" not in result["html"]
    html = FOOD_POOL_PAGE.read_text(encoding="utf-8")
    assert "`${kcal} 千卡`" in html


def test_round2_nhc_view_text() -> None:
    html = FOOD_POOL_PAGE.read_text(encoding="utf-8")
    assert "按地区、季节和全天热量，查看《成人肥胖食养指南》一日参考食谱。" in html
    assert "药食同源" not in html, "页面不再提药食同源"
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "药食同源材料（共 32 种）不进入食材池和食谱显示" not in readme


def test_round2_stir_fry_protein_returns_and_is_seasoned() -> None:
    result = run_food_pool_probe(
        """
state.carb = "millet-rice";
state.protein = "lean-pork";
state.fibers = ["celery", "wood-ear"];
state.templateId = "stir-fry";
const recipe = buildFinalRecipe();
({ steps: recipe.steps, title: recipe.menuTitle, card: COOKING_TEMPLATES.find((t) => t.id === "stir-fry").steps });
"""
    )
    steps = result["steps"]
    assert any("倒回瘦猪肉" in step for step in steps), steps
    assert any("临出锅前" in step and "翻匀" in step for step in steps), steps
    assert result["title"] == "少油快炒：瘦猪肉 + 芹菜、木耳（配小米 / 二米饭）"
    assert "临出锅前加少许调料翻匀" in result["card"][2]
    assert "关火后再调味" not in " ".join(result["card"])


def test_round2_steam_pan_steps_steam_then_mix() -> None:
    result = run_food_pool_probe(
        """
state.carb = "sweet-potato";
state.protein = "chicken-leg";
state.fibers = ["eggplant"];
state.templateId = "steam-pan";
const recipe = buildFinalRecipe();
const template = COOKING_TEMPLATES.find((t) => t.id === "steam-pan");
({ steps: recipe.steps, tools: template.tools, cardSteps: template.steps, title: template.title });
"""
    )
    text = " ".join(result["steps"])
    assert result["title"] == "蒸后拌模板"
    assert result["tools"] == "蒸锅 + 拌碗"
    assert "蒸熟后" in text and "拌" in text, text
    assert "煎" not in text and "焖" not in text, text
    assert "煎" not in " ".join(result["cardSteps"])


def test_round2_starchy_carbs_and_egg_portion() -> None:
    result = run_food_pool_probe(
        """
const out = {};
for (const id of ["yam", "sweet-potato", "purple-sweet-potato"]) {
  state.carb = id; state.protein = null; state.fibers = []; state.snacks = [];
  out[id] = buildAnalysis();
}
state.carb = "brown-rice"; state.protein = "egg"; state.fibers = ["tomato"]; state.templateId = "soup";
out.egg = buildFinalRecipe().portionNote;
out;
"""
    )
    for food in ["yam", "sweet-potato", "purple-sweet-potato"]:
        assert any("不再叠米饭" in item for item in result[food]), result[food]
    assert "鸡蛋 1–2 个" in result["egg"]
    assert "掌心" not in result["egg"]


def test_round2_season_text_is_compact() -> None:
    result = run_food_pool_probe(
        """
({
  all: seasonText({ seasonal: ["spring", "summer", "autumn", "winter"] }),
  aw: seasonText({ seasonal: ["autumn", "winter"] }),
  ssa: seasonText({ seasonal: ["spring", "summer", "autumn"] }),
  beef: byId["lean-beef"].seasonal.length,
  celtuce: byId["celtuce"].seasonal
})
"""
    )
    assert result == {"all": "全年", "aw": "秋冬", "ssa": "春夏秋", "beef": 4, "celtuce": ["spring", "autumn"]}


def test_round2_vegetables_not_orange() -> None:
    result = run_food_pool_probe(
        "FOODS.fibers.map((f) => priorityClass(f.priority)).filter(Boolean)"
    )
    assert result == []


def test_round2_visual_rules() -> None:
    css = page_css()
    top = top_level_css(css)
    assert "scrollbar-gutter" not in css
    assert '"SimSun"' not in css
    assert re.search(r"\.food-grid > \.food-search-hint\s*\{[^}]*grid-column:\s*1 / -1", css)
    assert "::-webkit-search-cancel-button" in css
    assert re.search(r"left:\s*calc\(50% \+ 22px\);\s*right:\s*calc\(-50% \+ 14px\);", top)
    desktop = "".join(media_blocks(css, "(min-width: 1040px)"))
    assert re.search(r"\.meal-progress\s*\{[^}]*grid-column:\s*1 / 2;", desktop)
    assert re.search(r"\.nhc-view\s*\{[^}]*max-width:\s*920px;", desktop)
    hover = "".join(media_blocks(css, "(hover: hover) and (pointer: fine)"))
    assert ".step-toggle:hover" in hover and "button.template-card:hover" in hover
    assert re.search(r'\[data-step="snack"\]:not\(\.is-complete\)\s*\{[^}]*border-style:\s*dashed', top)
    assert "white-space: nowrap" in (rule_body(top, ".source-note a") or "")
