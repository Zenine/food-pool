#!/usr/bin/env python3
"""检查 site/index.html 关键文字颜色对的 WCAG 对比度。

颜色从页面内联样式中按选择器读取（支持 var()、#hex、rgb/rgba），
半透明颜色先叠到其背景上再计算。任何一组低于阈值即非零退出。
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

PAGE = Path(__file__).resolve().parents[1] / "site" / "index.html"

RGB = tuple[float, float, float]


def load_css() -> str:
    html = PAGE.read_text(encoding="utf-8")
    match = re.search(r"<style>([\s\S]*?)</style>", html)
    if not match:
        sys.exit("找不到内联样式")
    # 只看顶层规则（媒体查询内的覆盖不参与基础配色判断）
    css = match.group(1)
    css = re.sub(r"/\*[\s\S]*?\*/", "", css)
    return strip_media(css)


def strip_media(css: str) -> str:
    out, i = [], 0
    while True:
        start = css.find("@media", i)
        if start == -1:
            out.append(css[i:])
            return "".join(out)
        out.append(css[i:start])
        depth, pos = 0, css.index("{", start)
        for pos in range(pos, len(css)):
            depth += {"{": 1, "}": -1}.get(css[pos], 0)
            if depth == 0:
                break
        i = pos + 1


CSS = load_css()


def prop(selector: str, name: str) -> str:
    value = None
    for match in re.finditer(r"([^{}]+)\{([^{}]*)\}", CSS):
        selectors = [s.strip() for s in match.group(1).split(",")]
        if selector not in selectors:
            continue
        for decl in match.group(2).split(";"):
            if ":" in decl:
                key, val = decl.split(":", 1)
                if key.strip() == name:
                    value = val.strip()
    if value is None:
        raise KeyError(f"{selector} 没有 {name}")
    return value


def var(name: str) -> str:
    return prop(":root", name)


def parse(color: str) -> tuple[RGB, float]:
    color = color.strip()
    m = re.fullmatch(r"var\((--[\w-]+)(?:,[^)]*)?\)", color)
    if m:
        return parse(var(m.group(1)))
    if color.startswith("#"):
        h = color[1:]
        if len(h) == 3:
            h = "".join(c * 2 for c in h)
        return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)), 1.0
    m = re.fullmatch(r"rgba?\(([^)]*)\)", color)
    if m:
        parts = [p.strip() for p in m.group(1).split(",")]
        rgb = tuple(float(p) for p in parts[:3])
        alpha = float(parts[3]) if len(parts) > 3 else 1.0
        return rgb, alpha  # type: ignore[return-value]
    if color == "#fff" or color == "white":
        return (255, 255, 255), 1.0
    raise ValueError(f"无法解析颜色：{color}")


def over(fg: str, bg: RGB) -> RGB:
    rgb, alpha = parse(fg)
    return tuple(alpha * c + (1 - alpha) * b for c, b in zip(rgb, bg))  # type: ignore[return-value]


def luminance(rgb: RGB) -> float:
    def channel(c: float) -> float:
        c /= 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = (channel(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(a: RGB, b: RGB) -> float:
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def main() -> int:
    page_bg = over(var("--bg"), (255, 255, 255))
    paper = over(var("--paper"), page_bg)
    white = (255.0, 255.0, 255.0)
    hero_warm = over(var("--hero-warm"), page_bg)
    exec_bg = over(prop(".execution-item", "background"), paper)
    match_bg = over(prop(".template-card .template-match", "background"), white)
    primary_bg = over(prop(".primary-button", "background"), page_bg)
    panel_bg = over(prop(".nhc-view", "background"), page_bg)

    selected_bg = over(prop('.food-card[aria-pressed="true"]', "background"), white)
    seasonal_bg = over(prop(".chip.seasonal", "background"), white)
    current_sel = '.season-option.is-current-season:not([aria-pressed="true"])'
    current_season_bg = over(prop(current_sel, "background"), hero_warm)
    current_season_fg = prop(current_sel, "color")
    step_no_bg = over(prop(".recipe-card ol li::before", "background"), white)
    steps_bg = over(prop(".recipe-card ol", "background"), white)
    dish_bg = over(prop(".nhc-dishes li", "background"), white)
    empty_hint_bg = over(prop(".food-grid > .food-search-hint", "background"), white)
    count_hint_bg = over(prop(".food-search > .food-search-hint", "background"), page_bg)
    snack_sel = '[data-step="snack"]:not(.is-complete) .step-number'
    snack_no_bg = over(prop(snack_sel, "background"), white)
    snack_no_fg = prop(snack_sel, "color")

    pairs: list[tuple[str, RGB, RGB, float]] = [
        ("--muted 在页面底", over(var("--muted"), page_bg), page_bg, 4.5),
        ("--muted 在 hero 暖底（.season-head）", over(var("--muted"), hero_warm), hero_warm, 4.5),
        ("--muted 在白底卡片", over(var("--muted"), white), white, 4.5),
        ("执行卡字段 .execution-item span", over(prop(".execution-item span", "color"), exec_bg), exec_bg, 4.5),
        ("页脚 .source-note", over(prop(".source-note", "color"), page_bg), page_bg, 4.5),
        ("页脚链接 .source-note a", over(prop(".source-note a", "color"), page_bg), page_bg, 4.5),
        ("搜索框 placeholder", over(prop(".food-search input::placeholder", "color"), white), white, 4.5),
        (".template-card .template-match", over(prop(".template-card .template-match", "color"), match_bg), match_bg, 4.5),
        ("主按钮白字 .primary-button", over(prop(".primary-button", "color"), primary_bg), primary_bg, 4.5),
        ("原文链接 .nhc-source a", over(prop(".nhc-source a", "color"), panel_bg), panel_bg, 4.5),
        ("快捷配餐说明 .quick-random-note", over(prop(".quick-random-note", "color"), hero_warm), hero_warm, 4.5),
        ("餐盘份量 .plate-portion", over(prop(".plate-portion", "color"), white), white, 4.5),
        ("食材卡备注 .food-note", over(prop(".food-note", "color"), white), white, 4.5),
        ("来源标签 .chip.source（白底）", over(prop(".chip.source", "color"), white), white, 4.5),
        ("来源标签 .chip.source（选中卡底）", over(prop(".chip.source", "color"), selected_bg), selected_bg, 4.5),
        ("时令标签 .chip.seasonal", over(prop(".chip.seasonal", "color"), seasonal_bg), seasonal_bg, 4.5),
        ("当季提示按钮 .season-option.is-current-season", over(current_season_fg, current_season_bg), current_season_bg, 4.5),
        ("菜谱步骤编号", over(prop(".recipe-card ol li::before", "color"), step_no_bg), step_no_bg, 4.5),
        ("菜谱步骤正文", over(prop(".recipe-card ol li", "color"), steps_bg), steps_bg, 4.5),
        ("卫健委菜品用量 .nhc-dishes li span", over(var("--muted"), dish_bg), dish_bg, 4.5),
        ("搜索空态 .food-grid > .food-search-hint", over(var("--muted"), empty_hint_bg), empty_hint_bg, 4.5),
        ("搜索计数 .food-search > .food-search-hint", over(prop(".food-search-hint", "color"), count_hint_bg), count_hint_bg, 4.5),
        ("加餐步骤编号", over(snack_no_fg, snack_no_bg), snack_no_bg, 4.5),
        ("步骤状态 .step-state", over(prop(".step-state", "color"), over(prop(".step-state", "background"), white)),
         over(prop(".step-state", "background"), white), 4.5),
    ]

    failed = 0
    for name, fg, bg, need in pairs:
        value = ratio(fg, bg)
        ok = value >= need
        failed += not ok
        print(f"{'通过' if ok else '不达标'}  {value:5.2f}:1 (需 ≥{need})  {name}")
    print(f"共 {len(pairs)} 组，{failed} 组不达标")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
