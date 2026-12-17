#!/usr/bin/env python3
"""用 Playwright 在多个宽度下检查 site/index.html 的版式（手动运行，不进 verify.sh）。

用法：
  export XDG_DATA_HOME=$HOME/.local/share PLAYWRIGHT_BROWSERS_PATH=$HOME/.cache/ms-playwright
  python3 scripts/check_layout.py                    # 只检查
  python3 scripts/check_layout.py --screenshots DIR  # 另存电脑 1280 / 手机 390 各 4 张整页截图

检查项：无横向滚动；375 宽食材网格 2 列；1280 宽“一键随机生成一餐”不折行；
卫健委食谱原文链接不是浏览器默认蓝；可点元素互不重叠（嵌套元素除外）；按钮文字不溢出。
"""
from __future__ import annotations

import argparse
import contextlib
import functools
import http.server
import sys
import threading
from pathlib import Path

from playwright.sync_api import Page, sync_playwright

SITE = Path(__file__).resolve().parents[1] / "site"
WIDTHS = [320, 375, 414, 768, 1024, 1280]

OVERLAP_JS = r"""
() => {
  const sel = 'button, a[href], input, summary, select, textarea, [role="button"]';
  const items = [...document.querySelectorAll(sel)].filter((el) => {
    const r = el.getBoundingClientRect();
    return r.width > 0 && r.height > 0 && el.checkVisibility({ checkVisibilityCSS: true });
  });
  const rects = items.map((el) => {
    const r = el.getBoundingClientRect();
    return { el, l: r.left + scrollX, t: r.top + scrollY, r: r.right + scrollX, b: r.bottom + scrollY };
  });
  const label = (el) => `${el.tagName.toLowerCase()}.${el.className || ''} "${(el.textContent || el.value || '').replace(/\s+/g, ' ').trim().slice(0, 16)}"`;
  const hits = [];
  for (let i = 0; i < rects.length; i++) {
    for (let j = i + 1; j < rects.length; j++) {
      const a = rects[i], b = rects[j];
      if (a.el.contains(b.el) || b.el.contains(a.el)) continue;
      const w = Math.min(a.r, b.r) - Math.max(a.l, b.l);
      const h = Math.min(a.b, b.b) - Math.max(a.t, b.t);
      if (w > 1 && h > 1) hits.push(`${label(a.el)} ↔ ${label(b.el)}`);
    }
  }
  return hits.slice(0, 10);
}
"""

CLIPPED_JS = r"""
() => [...document.querySelectorAll('button')]
  .filter((el) => {
    if (!el.checkVisibility({ checkVisibilityCSS: true })) return false;
    const range = document.createRange();
    range.selectNodeContents(el);
    const text = range.getBoundingClientRect();
    const box = el.getBoundingClientRect();
    return text.width > 0 && (text.left < box.left - 1 || text.right > box.right + 1);
  })
  .map((el) => el.textContent.replace(/\s+/g, ' ').trim().slice(0, 16))
  .slice(0, 10)
"""

TEXT_LINES_JS = """
(el) => {
  const range = document.createRange();
  range.selectNodeContents(el);
  const tops = new Set([...range.getClientRects()].map((r) => Math.round(r.top)));
  return tops.size;
}
"""


@contextlib.contextmanager
def serve_site():
    class QuietHandler(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *args) -> None:
            pass

    handler = functools.partial(QuietHandler, directory=str(SITE))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_address[1]}/index.html"
    finally:
        server.shutdown()


def open_page(browser, url: str, width: int) -> Page:
    context = browser.new_context(viewport={"width": width, "height": 800}, reduced_motion="reduce")
    page = context.new_page()
    page.goto(url)
    page.wait_for_load_state("networkidle")
    return page


def check_width(browser, url: str, width: int) -> list[str]:
    errors: list[str] = []
    page = open_page(browser, url, width)

    def overflow(tag: str) -> None:
        scroll, inner = page.evaluate("[document.documentElement.scrollWidth, innerWidth]")
        if scroll > inner:
            errors.append(f"{width}px {tag}：横向滚动 scrollWidth={scroll} > {inner}")

    def overlaps(tag: str) -> None:
        for hit in page.evaluate(OVERLAP_JS):
            errors.append(f"{width}px {tag}：可点元素重叠 {hit}")
        for text in page.evaluate(CLIPPED_JS):
            errors.append(f"{width}px {tag}：按钮文字溢出 {text}")

    overflow("初始")
    overlaps("初始")

    if width == 375:
        columns = page.evaluate(
            "getComputedStyle(document.querySelector('[data-role=\"carb-grid\"]')).gridTemplateColumns.split(' ').length"
        )
        if columns != 2:
            errors.append(f"375px：食材网格应为 2 列，实际 {columns} 列")

    if width == 1280:
        button = page.locator('[data-action="random"]')
        lines = button.evaluate(TEXT_LINES_JS)
        if lines != 1:
            errors.append(f"1280px：“一键随机生成一餐”折成 {lines} 行")

    page.click('[data-action="random"]')
    page.wait_for_timeout(200)
    overflow("随机一餐后")
    overlaps("随机一餐后")

    page.fill('[data-role="food-search"]', "鱼")
    page.wait_for_timeout(200)
    overflow("搜索后")
    overlaps("搜索后")

    page.click('[data-action="view"][data-view="nhc"]')
    page.wait_for_timeout(200)
    overflow("卫健委食谱")
    overlaps("卫健委食谱")
    color = page.evaluate("getComputedStyle(document.querySelector('.nhc-source a')).color")
    if color == "rgb(0, 0, 238)":
        errors.append(f"{width}px：原文链接仍是浏览器默认蓝 {color}")

    page.context.close()
    return errors


def screenshots(browser, url: str, out: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    for name, width in (("desktop", 1280), ("mobile", 390)):
        page = open_page(browser, url, width)
        page.screenshot(path=str(out / f"{name}-1-initial.png"), full_page=True)
        page.click('[data-action="random"]')
        page.wait_for_timeout(300)
        page.screenshot(path=str(out / f"{name}-2-random.png"), full_page=True)
        page.fill('[data-role="food-search"]', "鱼")
        page.wait_for_timeout(300)
        page.screenshot(path=str(out / f"{name}-3-search.png"), full_page=True)
        page.click('[data-action="view"][data-view="nhc"]')
        page.wait_for_timeout(300)
        page.screenshot(path=str(out / f"{name}-4-nhc.png"), full_page=True)
        page.context.close()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--screenshots", type=Path, help="把 8 张整页截图存到该目录")
    args = parser.parse_args()

    errors: list[str] = []
    with serve_site() as url, sync_playwright() as p:
        browser = p.chromium.launch()
        for width in WIDTHS:
            found = check_width(browser, url, width)
            print(f"{width}px：{'通过' if not found else f'{len(found)} 项问题'}")
            errors += found
        if args.screenshots:
            screenshots(browser, url, args.screenshots)
            print(f"截图已存到 {args.screenshots}")
        browser.close()

    for error in errors:
        print("  " + error)
    print("全部通过" if not errors else f"共 {len(errors)} 项问题")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
