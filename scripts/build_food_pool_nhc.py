#!/usr/bin/env python3
"""从《成人肥胖食养指南（2024年版）》附录 3 原文生成选餐器数据 site/nhc-data.js。

输入（默认在 --src 目录）：
  dl/g.pdf  国家卫健委官网 PDF（用 pdftotext -bbox-layout 取行坐标，按表格几何切分餐次）
  byc.json  食材去重清单（按类别分组），用于食材池分类

用法：python3 scripts/build_food_pool_nhc.py [--src DIR] [--out FILE] [--stats]
输出确定：同样输入得到同样字节。
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SRC = ROOT / "data" / "nhc-2024"
DEFAULT_OUT = ROOT / "site" / "nhc-data.js"
INDEX_HTML = ROOT / "site" / "index.html"

SOURCE_LABEL = "卫健委指南 2024"
SOURCE_URL = (
    "https://www.nhc.gov.cn/wjw/c100378/202402/afd5dda4bd6745fda10aad8d43a16369/"
    "files/1732845128308_77058.pdf"
)

REGIONS = [
    ("东北", "表 3.1"), ("西北", "表 3.2"), ("华北", "表 3.3"), ("华东", "表 3.4"),
    ("华中", "表 3.5"), ("西南", "表 3.6"), ("华南", "表 3.7"),
]
# 常用池：华东食谱中出现次数 >= COMMON_MIN_COUNT 的食材（原有 74 种页面里恒为常用池）
COMMON_REGION = "华东"
COMMON_MIN_COUNT = 2
SEASONS = {"春": "spring", "夏": "summer", "秋": "autumn", "冬": "winter"}
SEASON_ORDER = ["spring", "summer", "autumn", "winter"]
MEALS = ["早餐", "加餐", "中餐", "晚餐"]

# 药食同源材料：一律不用（用户 2026-12-17 指定的 32 种清单）
BANNED = [
    "八角茴香", "决明子", "小茴香", "当归", "枳椇子", "桂花", "桑叶", "桔梗", "槐花", "橘皮",
    "火麻仁", "玉竹", "玫瑰", "甜杏仁", "白茅根", "百合", "砂仁", "紫苏籽", "罗汉果", "肉桂",
    "花椒", "茯苓", "荷叶", "莱菔子", "菊花", "蒲公英", "郁李仁", "酸枣仁", "黄精", "黄芪",
    "黄菊花", "黑胡椒",
]
# 去掉药食同源材料后菜名残缺时的改名（None 表示整道菜去掉）
NAME_OVERRIDES = {
    "青花椒蒸鱼": "蒸鱼", "粉蒸蒲公英": None, "药膳烧鸡": "烧鸡", "补气猪心汤": "猪心汤",
    "百合炒鸡": "西芹炒鸡", "肉末豆腐蒸槐花": "肉末蒸豆腐",
}
NAME_FALSE_POSITIVE = ["桂花鱼"]
NAME_SHORT_FORMS = {"火麻仁": ["麻仁"], "甜杏仁": ["杏仁"]}  # 菜名里的简称  # 菜名里含禁用词但并非该材料

# 与页面现有 74 种食材同义的写法 -> 现有 id（不新增条目）
EXISTING_ALIASES = {
    "糙米": "brown-rice", "黑米": "black-rice", "紫米": "black-rice", "小米": "millet-rice",
    "燕麦": "oats", "燕麦米": "oats", "燕麦片": "oats", "玉米": "corn", "土豆": "potato",
    "芋头": "taro", "豆腐干": "dried-tofu", "荔浦芋头": "taro", "莲藕": "lotus-root", "藕片": "lotus-root",
    "山药": "yam", "南瓜": "pumpkin", "老南瓜": "pumpkin", "红薯": "sweet-potato",
    "紫薯": "purple-sweet-potato", "藜麦": "quinoa", "荞麦面": "soba", "荞麦面条": "soba",
    "明虾": "shrimp", "河虾": "shrimp", "鲈鱼": "fish", "淡水鲈鱼": "fish", "草鱼": "fish",
    "鲩鱼": "fish", "鸡肉": "chicken", "鸡胸肉": "chicken", "鸡腿肉": "chicken-leg",
    "鸡蛋": "egg", "豆腐": "tofu", "南豆腐": "tofu", "北豆腐": "tofu", "嫩豆腐": "tofu",
    "香干": "dried-tofu", "干豆腐": "dried-tofu", "豆皮": "tofu-skin", "千张": "tofu-skin",
    "豆腐皮": "tofu-skin", "毛豆": "edamame", "猪瘦肉": "lean-pork", "猪里脊肉": "lean-pork",
    "瘦肉": "lean-pork", "牛瘦肉": "lean-beef", "牛里脊肉": "lean-beef", "鸭肉": "skinless-duck",
    "羊瘦肉": "lean-lamb", "花蛤": "shellfish", "蛤蜊": "shellfish",
    "菠菜": "spinach", "小菠菜": "spinach", "生菜": "lettuce", "空心菜": "water-spinach",
    "茼蒿": "chrysanthemum", "油麦菜": "youmaicai", "上海青": "bok-choy", "小白菜": "bok-choy",
    "小青菜": "bok-choy", "芥兰": "chinese-broccoli", "西兰花": "broccoli", "菜花": "cauliflower",
    "圆白菜": "cabbage", "紫甘蓝": "purple-cabbage", "娃娃菜": "napa", "香菇": "shiitake",
    "口蘑": "mushroom", "蘑菇": "mushroom", "木耳": "wood-ear", "平菇": "oyster-mushroom",
    "金针菇": "enoki", "杏鲍菇": "king-oyster", "蟹味菇": "shimeji", "白玉菇": "shimeji",
    "黄瓜": "cucumber", "嫩黄瓜": "cucumber", "西红柿": "tomato", "芹菜": "celery", "香芹": "celery",
    "冬瓜": "winter-melon", "西葫芦": "zucchini", "白萝卜": "radish", "胡萝卜": "carrot",
    "苦瓜": "bitter-melon", "丝瓜": "loofah", "莴笋": "celtuce", "青笋": "celtuce", "茄子": "eggplant",
    "柿子椒": "pepper", "海带": "kelp", "昆布": "kelp", "紫菜": "nori",
    "鸡": "chicken", "牛肉": "lean-beef", "猪肉": "lean-pork", "羊肉": "lean-lamb",
    "苹果": "apple", "红香蕉苹果": "apple", "樱桃": "cherry", "车厘子": "cherry", "草莓": "strawberry",
    "柚子": "grapefruit", "沙田柚": "grapefruit", "文旦": "grapefruit", "核桃仁": "walnut",
    "干核桃仁": "walnut",
}

# 同类写法合并到同一条新食材（别名 -> 规范名）
MERGE_NAMES = {
    "大米": "大米", "粳米": "大米", "大米/粳米": "大米",
    "脱脂牛奶": "牛奶", "低脂牛奶": "牛奶", "纯牛奶": "牛奶",
    "无糖酸奶": "酸奶", "低脂酸奶": "酸奶", "无糖豆浆": "豆浆", "无糖黑豆浆": "豆浆",
    "圣女果": "樱桃番茄", "赤小豆等杂豆": "赤小豆", "姜": "生姜", "仔姜": "生姜",
    "葱": "葱", "大葱": "葱", "小葱": "葱", "香葱": "葱", "葱花": "葱", "葱姜": "葱", "葱姜丝": "葱",
    "低脂奶粉": "奶粉", "冻玉米粒": "玉米", "冻虾仁": "虾仁", "去皮基围虾": "基围虾", "土豆泥": "土豆",
    "山药泥": "山药", "铁棍山药": "山药", "干辣椒": "辣椒", "红辣椒": "辣椒", "鲜辣椒": "辣椒",
    "河蚌肉": "河蚌", "泡仔姜": "泡姜", "湿米粉": "米粉", "细米粉": "米粉", "煮鸡蛋": "鸡蛋",
    "牛百叶（黑）": "牛百叶", "猪里脊肉丝": "猪里脊肉", "甘薯": "红薯", "红心火龙果": "火龙果",
    "红柿子椒": "柿子椒", "黄柿子椒": "柿子椒", "红薯叶": "红薯藤叶", "老鸭": "鸭肉", "胡萝卜丝": "胡萝卜",
    "茼蒿菜": "茼蒿", "草鱼块": "草鱼", "莲花白": "圆白菜", "豆面粉": "大豆粉", "黄豆粉": "大豆粉",
    "青稞米": "青稞", "青蒜叶": "青蒜", "鲜杏鲍菇": "杏鲍菇", "鲜海虾": "海虾", "鲜蘑": "蘑菇",
    "鲜蘑菇": "蘑菇", "枸杞子原浆": "枸杞子", "海带丝": "海带", "豆腐干": "豆腐干", "卤豆腐干": "豆腐干",
    "黄瓤土豆": "土豆", "干霸王花 1 小捆": "干霸王花",
    "鲜山药": "山药", "鲜虾仁": "虾仁", "牛肉": "牛肉", "水果玉米": "玉米", "糯玉米": "玉米",
    "玉米粒": "玉米", "玉米碴": "玉米", "玉米糁": "玉米", "桃仁": "桃仁", "板栗仁": "板栗",
    "桃": "桃子", "白菜": "白菜", "大白菜": "白菜", "杭白菜": "白菜", "青菜": "小青菜",
}

# 不是食材（成品菜、半成品名或残句），不进食材池
NOT_INGREDIENTS = {"冬菜虾仁小馄饨", "饺子汤", "荷叶半张", "花卷(面粉)", "馒头(面粉)", "排粉", "葱、姜"}

CATEGORY_GROUP = {
    "主食/谷薯杂豆": ("carbs", "主食杂豆"),
    "肉禽鱼虾蛋": ("proteins", "肉禽鱼虾蛋"),
    "豆制品与奶": ("proteins", "豆制品与奶"),
    "蔬菜": ("fibers", "蔬菜"),
    "菌藻": ("fibers", "菌藻"),
    "水果": ("snacks", "水果"),
    "坚果": ("snacks", "坚果"),
    "调味与油": ("seasonings", "调味与油"),
}
EXTRA_SEASONINGS = {"植物油", "盐"}
# byc.json 没有归类的写法
EXTRA_CATEGORY = {
    "小米面": "主食/谷薯杂豆", "荞麦面粉": "主食/谷薯杂豆", "尖椒": "蔬菜", "紫苏叶": "蔬菜",
    "奶粉": "豆制品与奶", "米粉条": "主食/谷薯杂豆",
}


TITLE_RE = re.compile(r"(春|夏|秋|冬)季食谱 ?(\d)（总能量约? ?(\d+) ?kcal）")
LINE_RE = re.compile(r'<line xMin="([\d.]+)" yMin="([\d.]+)" xMax="[\d.]+" yMax="([\d.]+)">(.*?)</line>', re.S)
WORD_RE = re.compile(r">([^<]*)</word>")


def pdf_lines(pdf: Path):
    """用 pdftotext -bbox-layout 取每行的页码、坐标和文字（几何位置比纯文本版式可靠）。"""
    html = subprocess.run(["pdftotext", "-bbox-layout", str(pdf), "-"], check=True,
                          capture_output=True, text=True).stdout
    out = []
    for page_no, page in enumerate(html.split("<page ")[1:], 1):
        for m in LINE_RE.finditer(page):
            text = " ".join(WORD_RE.findall(m[4])).strip()
            out.append({"page": page_no, "x": float(m[1]), "y0": float(m[2]), "y1": float(m[3]), "text": text})
    return out


def join_dish_lines(texts):
    buf, depth, dishes = "", 0, []
    for t in texts:
        if depth > 0:
            if re.search(r"[\u4e00-\u9fff】*]$", buf) and re.match(r"^\d", t):
                buf += " "
            buf += t
        else:
            buf = t
        depth = len(re.findall("[（(]", buf)) - len(re.findall("[）)]", buf))
        if depth <= 0:
            dishes.append(buf)
            buf, depth = "", 0
    if buf:
        dishes.append(buf)
    return dishes


def table_rules(pdf: Path):
    """渲染各页并找出贯穿表格的水平线（单元格边界），返回 {页码: [y(pt)...]}。"""
    import tempfile
    from PIL import Image
    import numpy as np
    rules = {}
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["pdftoppm", "-r", "100", "-gray", "-png", str(pdf), f"{tmp}/p"], check=True)
        for png in sorted(Path(tmp).glob("p-*.png")):
            page_no = int(png.stem.split("-")[1])
            img = np.array(Image.open(png).convert("L"))
            ys = [y for y, v in enumerate((img < 200).mean(axis=1)) if v > 0.45]
            merged = []
            for y in ys:
                if merged and y - merged[-1][-1] <= 1:
                    merged[-1].append(y)
                else:
                    merged.append([y])
            rules[page_no] = [round(sum(g) / len(g) * 0.72, 2) for g in merged]
    return rules


def cell_key(page, y, rules):
    return page, sum(1 for r in rules.get(page, []) if r < y)


def split_cells(dish_lines, labels, rules):
    """按表格横线切成单元格，把标签挂到所在单元格；被分页切开的单元格合并。"""
    groups = {}
    order = []
    for ln in dish_lines:
        key = cell_key(ln["page"], (ln["y0"] + ln["y1"]) / 2, rules)
        if key not in groups:
            groups[key] = {"page": ln["page"], "lines": [], "meal": None}
            order.append(key)
        groups[key]["lines"].append(ln)
    for meal, page, yc in labels:
        key = cell_key(page, yc, rules)
        if key not in groups or groups[key]["meal"]:
            raise ValueError(f"标签 {meal} 无法对应单元格")
        groups[key]["meal"] = meal
    segs = [groups[k] for k in order]
    merged, pending = [], None
    for i, sg in enumerate(segs):
        if pending:
            sg["lines"] = pending["lines"] + sg["lines"]
            pending = None
        if sg["meal"] is None:
            if merged and merged[-1]["page"] != sg["page"]:
                merged[-1]["lines"] += sg["lines"]
                continue
            if i + 1 < len(segs) and segs[i + 1]["page"] != sg["page"]:
                pending = sg
                continue
            raise ValueError("单元格缺少餐次标签")
        merged.append(sg)
    if pending:
        raise ValueError("末尾单元格缺少餐次标签")
    return merged


def parse_recipes_from_pdf(pdf: Path):
    recipes, cur, region = [], None, None
    lines = sorted(pdf_lines(pdf), key=lambda l: (l["page"], l["y0"], l["x"]))
    for ln in lines:
        t = ln["text"]
        m = re.match(r"^(?:表 ?3\.\d\s*)?(东北|西北|华北|华东|华中|西南|华南)地区四季食谱(?:示例)?$", t)
        if m:
            region = m[1]
            continue
        m = TITLE_RE.search(t)
        if m and region:
            cur = {"region": region, "season": SEASONS[m[1]], "idx": int(m[2]), "kcal": int(m[3]),
                   "dish_lines": [], "labels": [], "tail": "", "open": True}
            recipes.append(cur)
            continue
        if cur is None or not cur["open"]:
            continue
        if t.startswith("全天总用量"):
            cur["tail"] = t[len("全天总用量"):].lstrip("：: ")
            cur["open"] = False
            continue
        if t in MEALS and 100 < ln["x"] < 125:
            cur["labels"].append((t, ln["page"], (ln["y0"] + ln["y1"]) / 2))
        elif 140 < ln["x"] < 200 and not re.match(r"^\d+$", t):
            cur["dish_lines"].append(ln)
    return recipes


def tidy(s: str) -> str:
    s = s.replace("*", "").strip()
    s = re.sub(r"【([^】]*)】", r"（\1）", s)
    return s


AMOUNT_RE = re.compile(
    r"^(.*?)\s*((?:[＜<]?\d+(?:\.\d+)?\s*(?:g|mL|ml|kg|L|颗|个|片|朵|小捆|张|根|勺|粒)?|适量|半张))$"
)


def split_items(inner: str):
    """按 ，、 切分食材；方括号【】内的顿号不切（如“花椒【青、麻】”）。"""
    parts, buf, depth = [], "", 0
    for ch in inner:
        if ch in "【（(":
            depth += 1
        elif ch in "】）)":
            depth -= 1
        if ch in "，、," and depth <= 0:
            parts.append(buf)
            buf = ""
        else:
            buf += ch
    parts.append(buf)
    return [x for x in parts if x.strip()]


def parse_item(raw: str):
    raw = raw.strip()
    m = AMOUNT_RE.match(raw)
    name, amount = (m[1], m[2].replace(" ", "")) if m else (raw, "")
    return {"raw": name, "name": tidy(name), "amount": amount}


def parse_dish(text: str):
    text = text.replace("(", "（").replace(")", "）").strip().rstrip("；;。")
    m = re.match(r"^(.*?)（(.*)）\s*$", text)
    if m and "（" not in m[1].replace("（毛重）", ""):
        name, inner = m[1], m[2]
    else:
        name, inner = text, ""
    items = [parse_item(x) for x in split_items(inner)] if inner else []
    return {"rawname": name.strip(), "name": tidy(name), "items": items}


def base_name(raw: str) -> str:
    s = re.sub(r"【[^】]*】", "", raw).replace("*", "").strip()
    return s


def banned_hit(name: str) -> bool:
    b = re.sub(r"^(鲜|干|去皮)", "", base_name(name))
    b = re.sub(r"(粉|适量|\s*\d.*)$", "", b)
    return b in BANNED or b.startswith("荷叶")


def filter_dish(dish):
    """去掉药食同源材料；只剩该材料或菜名无法保留时整道菜去掉。返回 (dish|None, removed_items)。"""
    removed = []
    kept = []
    for it in dish["items"]:
        if banned_hit(it["raw"]):
            removed.append(base_name(it["raw"]))
        else:
            kept.append(it)
    name = dish["name"]
    terms = list(BANNED)
    for base in removed:
        terms += NAME_SHORT_FORMS.get(base, [])
    for term in terms:
        if term in name and not any(fp in name for fp in NAME_FALSE_POSITIVE):
            name = name.replace(term, "")
            if term in BANNED:
                removed.append(term)
    if dish["rawname"] in NAME_OVERRIDES:
        if NAME_OVERRIDES[dish["rawname"]] is None:
            return None, removed
        name = NAME_OVERRIDES[dish["rawname"]]
    if dish["items"] and not kept:
        return None, removed
    if len(re.sub(r"[（）()\s]", "", name)) < 2:
        return None, removed
    return {"rawname": dish["rawname"], "name": name, "items": kept}, removed


def canonical(raw: str) -> str:
    b = base_name(raw)
    b = MERGE_NAMES.get(b, b)
    return b


def parse_source(src: Path):
    pdf = src / "dl" / "g.pdf"
    result, removed_log = [], []
    recipes = parse_recipes_from_pdf(pdf)
    rules = table_rules(pdf)
    if len(recipes) != 84:
        raise ValueError(f"食谱数 {len(recipes)} != 84")
    for rec in recipes:
        meals = []
        for sg in split_cells(rec["dish_lines"], rec["labels"], rules):
            parsed = []
            for text in join_dish_lines([ln["text"] for ln in sg["lines"]]):
                dish = parse_dish(text)
                fd, rem = filter_dish(dish)
                if rem:
                    removed_log.append((rec["region"], rec["season"], rec["kcal"], dish["name"], rem, fd is None))
                if fd:
                    parsed.append(fd)
            if parsed:
                meals.append({"meal": sg["meal"], "dishes": parsed})
        tail = rec["tail"]
        oil = re.search(r"油\s*([\d.]+)\s*g", tail)
        salt = re.search(r"盐\s*([＜<]?\s*[\d.]+)\s*g", tail)
        if not (oil and salt):
            raise ValueError(f"{rec['region']}{rec['season']}{rec['idx']} 缺油盐：{tail!r}")
        result.append({
            "region": rec["region"], "season": rec["season"], "idx": rec["idx"], "kcal": rec["kcal"],
            "meals": meals, "oil": f"{oil[1]}g", "salt": salt[1].replace(" ", "").replace("<", "＜") + "g",
        })
    return result, removed_log


def existing_foods():
    html = INDEX_HTML.read_text(encoding="utf-8")
    block = html[html.index("const FOODS = {"):html.index("const MAX_TEMPLATE_OPTIONS")]
    return dict(re.findall(r'\{ id: "([^"]+)", name: "([^"]+)"', block))


def build_pool(recipes, src: Path):
    byc = json.loads((src / "byc.json").read_text(encoding="utf-8"))
    existing = existing_foods()
    cat_of = {}
    for cat, names in byc.items():
        if cat not in CATEGORY_GROUP:
            continue
        for n in names:
            cat_of.setdefault(MERGE_NAMES.get(n, n), cat)
    # 出现过的食材及其季节（只统计过滤后保留的食材）
    seasons = {}
    east_count = {}
    for rec in recipes:
        for meal in rec["meals"]:
            for dish in meal["dishes"]:
                for it in dish["items"]:
                    if not canonical(it["raw"]):
                        continue
                    seasons.setdefault(canonical(it["raw"]), set()).add(rec["season"])
                    if rec["region"] == COMMON_REGION:
                        east_count[canonical(it["raw"])] = east_count.get(canonical(it["raw"]), 0) + 1
    for name, cat in EXTRA_CATEGORY.items():
        cat_of.setdefault(name, cat)
    for ing in EXTRA_SEASONINGS:
        cat_of[ing] = "调味与油"
        seasons.setdefault(ing, set()).update(SEASON_ORDER)
    pool = {"carbs": [], "proteins": [], "fibers": [], "snacks": [], "seasonings": []}
    unknown, merged_existing = set(), {}
    banned_set = set(BANNED)
    for name in sorted(cat_of):
        if name in banned_set or name in NOT_INGREDIENTS or name.startswith("荷叶"):
            continue
        if name in EXISTING_ALIASES:
            merged_existing[name] = EXISTING_ALIASES[name]
            continue
        if name in existing.values():
            merged_existing[name] = name
            continue
        group, label = CATEGORY_GROUP[cat_of[name]]
        # 出现季节：食谱里没出现（被过滤的菜里才有）的按四季
        ss = [s for s in SEASON_ORDER if s in seasons.get(name, set())] or list(SEASON_ORDER)
        fid = "nhc-" + hashlib.sha1(name.encode("utf-8")).hexdigest()[:8]
        pool[group].append({
            "id": fid, "name": name, "priority": label, "imageKey": name, "alt": name,
            "seasonal": ss, "note": "卫健委食谱示例常用食材。", "source": SOURCE_LABEL,
            "eastCount": east_count.get(name, 0),
            "tier": "common" if east_count.get(name, 0) >= COMMON_MIN_COUNT else "more",
        })
    for names in seasons:
        if names not in cat_of and names not in EXISTING_ALIASES and names not in existing.values():
            unknown.add(names)
    return pool, unknown, merged_existing


def build(src: Path):
    recipes, removed_log = parse_source(src)
    pool, unknown, merged = build_pool(recipes, src)
    out_recipes = []
    for rec in recipes:
        out_recipes.append({
            "region": rec["region"], "season": rec["season"], "idx": rec["idx"], "kcal": rec["kcal"],
            "oil": rec["oil"], "salt": rec["salt"],
            "meals": [
                {"meal": m["meal"], "dishes": [
                    {"name": d["name"], "items": [(it["name"] + it["amount"]).strip()
                                                  for it in d["items"]]}
                    for d in m["dishes"]
                ]} for m in rec["meals"]
            ],
        })
    data = {"source": {"label": SOURCE_LABEL, "title": "《成人肥胖食养指南（2024年版）》附录 3", "url": SOURCE_URL},
            "recipes": out_recipes, "foods": pool}
    return data, removed_log, unknown, merged


def render_js(data) -> str:
    body = json.dumps(data, ensure_ascii=False, indent=1)
    return ("// 由 scripts/build_food_pool_nhc.py 生成，请勿手改。\n"
            f"const NHC_DATA = {body};\n")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", type=Path, default=DEFAULT_SRC)
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT)
    ap.add_argument("--stats", action="store_true")
    args = ap.parse_args(argv)
    data, removed_log, unknown, merged = build(args.src)
    if unknown:
        print("未归类食材：", "、".join(sorted(unknown)), file=sys.stderr)
        return 1
    args.out.write_text(render_js(data), encoding="utf-8")
    if args.stats:
        print("食谱", len(data["recipes"]))
        print({k: len(v) for k, v in data["foods"].items()})
        new = [f for g in data["foods"].values() for f in g if f.get("tier")]
        print("新增常用", sum(f["tier"] == "common" for f in new), "更多", sum(f["tier"] == "more" for f in new))
        print("去掉药食同源条目", len(removed_log))
        for r in removed_log:
            print(r)
        print("合并到现有", len(merged))
    return 0


if __name__ == "__main__":
    sys.exit(main())
