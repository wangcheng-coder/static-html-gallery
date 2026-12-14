"""核对画廊数据和页面文件。筛选逻辑用 node 执行 gallery.js。"""

import json
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.request import urlopen
import subprocess

ROOT = Path(__file__).resolve().parents[1]
PAGES = (
    ("landing.md", "landing"),
    ("portfolio.md", "portfolio"),
    ("admin.md", "admin"),
    ("motion.md", "motion"),
    ("practice.md", "practice"),
    ("css.md", "css"),
)
NEEDS_BUILD = {"Cruip Tailwind landing", "Dev Portfolio", "Blur Admin"}
LISTS = {"awesome-portfolio-websites", "developer-portfolios", "portfolio-ideas"}


def badge_for(tag: str, name: str) -> str:
    if tag == "motion":
        return "动效库"
    if tag == "css":
        return "组件库"
    if name in NEEDS_BUILD:
        return "需要构建"
    if name in LISTS:
        return "清单"
    if name == "website-templates":
        return "合集"
    if name == "30 seconds of CSS":
        return "片段"
    return "模板"


def markdown_rows(path: Path) -> list[dict]:
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) != 4 or cells[0] == "项目" or cells[0].startswith("-"):
            continue
        rows.append({"name": cells[0], "use": cells[1], "look": cells[2], "url": cells[3]})
    return rows


def projects_from_js() -> list[dict]:
    text = (ROOT / "js" / "gallery.js").read_text(encoding="utf-8")
    marker = "const PROJECTS = "
    start = text.index(marker) + len(marker)
    data, _end = json.JSONDecoder().raw_decode(text[start:])
    return data


def test_catalog_matches_markdown_pages():
    expected = []
    for filename, tag in PAGES:
        for row in markdown_rows(ROOT / filename):
            expected.append({**row, "tag": tag, "badge": badge_for(tag, row["name"])})
    assert projects_from_js() == expected
    assert expected[0]["name"] == "Agency"
    assert any(item["name"] == "Skeleton" and item["badge"] == "组件库" for item in expected)


def test_filter_helpers():
    script = r"""
const gallery = require("./js/gallery.js");
const skeleton = gallery.PROJECTS.filter((item) => gallery.visible(item, "skeleton", "all"));
if (skeleton.length !== 1 || skeleton[0].name !== "Skeleton") process.exit(1);
const kits = gallery.PROJECTS.filter((item) => gallery.visible(item, "bootstrap", "css"));
if (!kits.some((item) => item.name === "Bootstrap")) process.exit(2);
if (kits.some((item) => item.tag !== "css")) process.exit(3);
const none = gallery.PROJECTS.filter((item) => gallery.visible(item, "没有这个项目zzz", "all"));
if (none.length !== 0) process.exit(4);
if (gallery.selectedTag("#admin") !== "admin") process.exit(5);
if (gallery.selectedTag("#missing") !== "all") process.exit(6);
if (gallery.nextTheme("light") !== "dark" || gallery.nextTheme("dark") !== "light") process.exit(7);
if (gallery.nextLang("zh") !== "en" || gallery.nextLang("en") !== "zh") process.exit(15);
const landing = gallery.PROJECTS.filter((item) => gallery.visible(item, "", "landing"));
if (landing.length === 0 || landing.some((item) => item.tag !== "landing")) process.exit(8);

function element() {
  const attrs = {};
  const node = {
    attrs,
    value: "",
    hidden: true,
    textContent: "",
    innerHTML: "",
    className: "",
    children: [],
    listeners: {},
    setAttribute(key, value) { attrs[key] = value; },
    getAttribute(key) { return attrs[key]; },
    addEventListener(type, fn) { node.listeners[type] = fn; },
    appendChild(child) { node.children.push(child); },
    querySelectorAll() { return node.children; }
  };
  return node;
}
const nodes = {};
["search", "filters", "cards", "empty", "count", "theme-toggle", "lang-toggle", "eyebrow", "title", "lede", "search-label", "footer-link"].forEach((id) => {
  nodes[id] = element();
});
const storage = {};
const doc = {
  location: { hash: "#css" },
  documentElement: element(),
  defaultView: {
    localStorage: {
      getItem(key) { return Object.prototype.hasOwnProperty.call(storage, key) ? storage[key] : null; },
      setItem(key, value) { storage[key] = value; }
    },
    matchMedia() { return { matches: false }; }
  },
  getElementById(id) { return nodes[id]; },
  createElement() { return element(); }
};
gallery.mount(doc);
if (!nodes.cards.innerHTML.includes("Skeleton")) process.exit(9);
if (nodes.cards.innerHTML.includes("Agency")) process.exit(10);
if (nodes.filters.children.length !== gallery.TAGS.length) process.exit(11);
nodes["theme-toggle"].listeners.click();
if (doc.documentElement.getAttribute("data-theme") !== "dark") process.exit(12);
if (storage["gallery-theme"] !== "dark") process.exit(13);
nodes.search.value = "没有这个项目zzz";
nodes.search.listeners.input();
if (nodes.empty.hidden !== false) process.exit(14);
nodes["lang-toggle"].listeners.click();
if (doc.documentElement.lang !== "en") process.exit(16);
if (storage["gallery-lang"] !== "en") process.exit(17);
if (nodes.title.textContent !== "Static HTML gallery") process.exit(18);
if (nodes.empty.textContent !== "No projects match.") process.exit(19);
if (nodes.count.textContent.indexOf("Showing ") !== 0) process.exit(20);
if (nodes.filters.children[0].textContent !== "All") process.exit(21);
if (nodes["theme-toggle"].textContent !== "Light") process.exit(22);
if (nodes.search.attrs.placeholder !== "Search projects, uses, or URLs") process.exit(23);
nodes["lang-toggle"].listeners.click();
if (doc.documentElement.lang !== "zh-CN") process.exit(24);
if (storage["gallery-lang"] !== "zh") process.exit(25);
if (nodes.title.textContent !== "好看的静态 HTML") process.exit(26);
if (nodes["theme-toggle"].textContent !== "浅色") process.exit(27);
if (nodes.filters.children[0].textContent !== "全部") process.exit(28);
"""
    subprocess.check_call(["node", "-e", script], cwd=ROOT)


def test_static_pages_load():
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    for marker in ('id="search"', 'id="filters"', 'id="theme-toggle"', 'id="lang-toggle"', 'id="cards"', 'src="js/gallery.js"', 'href="css/gallery.css"'):
        assert marker in html
    assert (ROOT / "css" / "gallery.css").stat().st_size > 0

    class Handler(SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=str(ROOT), **kwargs)

        def log_message(self, fmt, *args):
            return

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        port = server.server_address[1]
        for path in ("/index.html", "/css/gallery.css", "/js/gallery.js", "/README.md", "/landing.md", "/css.md"):
            with urlopen(f"http://127.0.0.1:{port}{path}") as response:
                body = response.read()
                assert response.status == 200
                assert body
        page = urlopen(f"http://127.0.0.1:{port}/index.html").read().decode("utf-8")
        assert "好看的静态 HTML" in page
    finally:
        server.shutdown()
