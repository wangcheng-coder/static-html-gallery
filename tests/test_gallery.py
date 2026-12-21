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


def test_multiword_filter_matches_every_term_across_catalog_fields():
    script = r"""
const {PROJECTS, visible} = require('./js/gallery.js');
const agency = PROJECTS.find(p => p.name === 'Agency');
if (!visible(agency, 'LANDING  Agency', 'all')) process.exit(1);
if (!visible(agency, 'agency\tlanding', 'landing')) process.exit(2);
if (visible(agency, 'agency missing_xyz', 'all')) process.exit(3);
if (visible(agency, 'agency landing', 'admin')) process.exit(4);
"""
    subprocess.run(["node", "-e", script], cwd=ROOT, check=True)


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
nodes.search.value = "component kit";
nodes.search.listeners.input();
if (!nodes.cards.innerHTML.includes('>Component kit</span>') || !nodes.cards.innerHTML.includes("Skeleton")) process.exit(29);
if (nodes.search.attrs.placeholder !== "Search projects, uses, or URLs") process.exit(23);
nodes["lang-toggle"].listeners.click();
if (doc.documentElement.lang !== "zh-CN") process.exit(24);
if (storage["gallery-lang"] !== "zh") process.exit(25);
if (nodes.title.textContent !== "好看的静态 HTML") process.exit(26);
if (nodes["theme-toggle"].textContent !== "浅色") process.exit(27);
if (nodes.filters.children[0].textContent !== "全部") process.exit(28);
"""
    subprocess.check_call(["node", "-e", script], cwd=ROOT)


def test_shareable_filter_hash():
    script = r"""
const gallery = require("./js/gallery.js");
const parsed = gallery.parseFilterHash("#tag=css&q=Pico&fav=1&sort=name");
if (parsed.tag !== "css" || parsed.query !== "Pico" || parsed.favoritesOnly !== true || parsed.sort !== "name") process.exit(1);
if (gallery.selectedTag("#admin") !== "admin") process.exit(2);
if (gallery.selectedTag("#missing") !== "all") process.exit(3);
if (gallery.selectedTag("#tag=motion") !== "motion") process.exit(4);
if (gallery.selectedTag("#tag=nope&q=x") !== "all") process.exit(5);
if (gallery.buildFilterHash({ tag: "all", query: "  ", favoritesOnly: false, sort: "" }) !== "") process.exit(6);
const built = gallery.buildFilterHash({ tag: "admin", query: "a&b", favoritesOnly: true, sort: "name" });
const again = gallery.parseFilterHash(built);
if (again.tag !== "admin" || again.query !== "a&b" || again.favoritesOnly !== true || again.sort !== "name") process.exit(7);
const shared = gallery.shareUrl(
  { href: "https://example.com/index.html#old" },
  { tag: "css", query: "Pico", favoritesOnly: false, sort: "catalog" }
);
if (shared !== "https://example.com/index.html#tag=css&q=Pico&sort=catalog") process.exit(8);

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
function firstName(html) {
  const match = String(html).match(/<h2><a [^>]*>([^<]+)<\/a><\/h2>/);
  return match ? match[1] : "";
}
const ids = ["search", "filters", "cards", "empty", "count", "theme-toggle", "lang-toggle", "favorites-toggle", "sort-toggle", "share-filter", "share-note", "permalink", "eyebrow", "title", "lede", "search-label", "footer-link"];
const storage = {};
storage[gallery.SORT_KEY] = "name";
storage[gallery.FAVORITES_KEY] = JSON.stringify(["Skeleton"]);
const replaced = [];
const nodes = {};
ids.forEach((id) => { nodes[id] = element(); });
const doc = {
  location: {
    hash: "#tag=css&fav=1",
    href: "https://example.com/gallery/index.html#tag=css&fav=1",
    origin: "https://example.com",
    pathname: "/gallery/index.html"
  },
  documentElement: element(),
  defaultView: {
    localStorage: {
      getItem(key) { return Object.prototype.hasOwnProperty.call(storage, key) ? storage[key] : null; },
      setItem(key, value) { storage[key] = value; }
    },
    matchMedia() { return { matches: false }; },
    history: {
      replaceState(_state, _title, url) { replaced.push(url); }
    },
    navigator: { clipboard: { writeText(value) { storage.copied = value; } } }
  },
  getElementById(id) { return nodes[id]; },
  createElement() { return element(); }
};
gallery.mount(doc);
if (nodes.search.value !== "") process.exit(9);
if (firstName(nodes.cards.innerHTML) !== "Skeleton") process.exit(10);
if (nodes.cards.innerHTML.includes("Pico")) process.exit(11);
if (nodes["favorites-toggle"].getAttribute("aria-pressed") !== "true") process.exit(12);
if (nodes["sort-toggle"].getAttribute("aria-pressed") !== "false") process.exit(13);
if (replaced.length !== 1 || replaced[0] !== "https://example.com/gallery/index.html#tag=css&fav=1&sort=catalog") process.exit(14);
if (nodes.permalink.textContent !== "#tag=css&fav=1&sort=catalog") process.exit(15);
if (nodes["share-filter"].textContent !== "复制筛选链接") process.exit(16);
nodes["share-filter"].listeners.click();
if (storage.copied !== "https://example.com/gallery/index.html#tag=css&fav=1&sort=catalog") process.exit(17);
if (nodes["share-note"].hidden !== false) process.exit(18);
if (nodes["share-note"].textContent !== storage.copied) process.exit(19);
nodes.search.value = "没有这个项目zzz";
nodes.search.listeners.input();
if (nodes.empty.hidden !== false) process.exit(20);
if (replaced[replaced.length - 1] !== "https://example.com/gallery/index.html#tag=css&q=%E6%B2%A1%E6%9C%89%E8%BF%99%E4%B8%AA%E9%A1%B9%E7%9B%AEzzz&fav=1&sort=catalog") process.exit(21);
nodes["lang-toggle"].listeners.click();
if (nodes["share-filter"].textContent !== "Copy filter link") process.exit(22);
if (nodes["share-note"].textContent !== storage.copied) process.exit(24);
doc.defaultView.navigator.clipboard = undefined;
nodes["share-filter"].listeners.click();
if (nodes["share-note"].attrs["data-copied"] !== "false") process.exit(25);
if (nodes["share-note"].textContent !== "Copy this link manually: " + replaced[replaced.length - 1]) process.exit(26);
if (nodes.permalink.textContent.indexOf("tag=css") !== 1 && nodes.permalink.textContent.indexOf("#tag=css") !== 0) process.exit(23);
"""
    subprocess.check_call(["node", "-e", script], cwd=ROOT)


def test_keyboard_moves_between_visible_cards():
    script = r"""
const gallery = require("./js/gallery.js");
if (gallery.focusStep(-1, 1, 3) !== 0) process.exit(1);
if (gallery.focusStep(-1, -1, 3) !== 2) process.exit(2);
if (gallery.focusStep(2, 1, 3) !== 0) process.exit(3);
if (gallery.focusStep(0, -1, 3) !== 2) process.exit(4);
if (gallery.focusStep(1, 1, 0) !== -1) process.exit(5);
if (gallery.typingInField({ id: "search" }) !== true) process.exit(6);
if (gallery.typingInField({ tagName: "TEXTAREA" }) !== true) process.exit(7);
if (gallery.typingInField({ id: "cards" }) !== false) process.exit(8);

function element() {
  const attrs = {};
  const node = {
    attrs,
    id: "",
    value: "",
    hidden: true,
    textContent: "",
    innerHTML: "",
    className: "",
    children: [],
    listeners: {},
    focused: false,
    setAttribute(key, value) { attrs[key] = value; },
    getAttribute(key) { return attrs[key]; },
    addEventListener(type, fn) { node.listeners[type] = fn; },
    appendChild(child) { node.children.push(child); },
    querySelectorAll() { return node.children; },
    focus() { node.focused = true; },
    blur() { node.focused = false; }
  };
  return node;
}
function focusedName(html) {
  const parts = String(html).split("<article ").slice(1);
  for (const part of parts) {
    if (part.indexOf('class="card kbd-on"') === 0) {
      const match = part.match(/<h2><a [^>]*>([^<]+)<\/a>/);
      return match ? match[1] : "";
    }
  }
  return "";
}
const landing = gallery.PROJECTS.filter((item) => item.tag === "landing");
const first = landing[0].name;
const second = landing[1].name;
const last = landing[landing.length - 1];
const ids = ["search", "filters", "cards", "empty", "count", "theme-toggle", "lang-toggle", "favorites-toggle", "sort-toggle", "share-filter", "share-note", "permalink", "kbd-hint", "eyebrow", "title", "lede", "search-label", "footer-link"];
const nodes = {};
ids.forEach((id) => { nodes[id] = element(); });
nodes.search.id = "search";
const storage = {};
const opened = [];
const doc = {
  listeners: {},
  location: { hash: "#landing" },
  documentElement: element(),
  defaultView: {
    localStorage: {
      getItem(key) { return Object.prototype.hasOwnProperty.call(storage, key) ? storage[key] : null; },
      setItem(key, value) { storage[key] = value; }
    },
    matchMedia() { return { matches: false }; },
    open(url) { opened.push(url); }
  },
  getElementById(id) { return nodes[id]; },
  createElement() { return element(); },
  addEventListener(type, fn) { doc.listeners[type] = fn; }
};
function press(key, target, extra) {
  const event = Object.assign({ key, target: target || {}, prevented: false, preventDefault() { event.prevented = true; } }, extra || {});
  doc.listeners.keydown(event);
  return event;
}
// Instrument only card-object lookups during initial rendering.
const indexOf = Array.prototype.indexOf;
let cardLookups = 0;
Array.prototype.indexOf = function (needle, ...rest) {
  if (needle && typeof needle === "object" && needle.url) cardLookups++;
  return indexOf.call(this, needle, ...rest);
};
try { gallery.mount(doc); } finally { Array.prototype.indexOf = indexOf; }
const renderedIds = [...nodes.cards.innerHTML.matchAll(/data-card="(\d+)"/g)].map(m => Number(m[1]));
if (cardLookups || renderedIds.length !== landing.length ||
    !renderedIds.every((id, i) => id === i)) throw Error("rendered card index");
if (nodes["kbd-hint"].textContent !== "方向键移动，回车打开，F 收藏，/ 搜索") process.exit(9);
if (focusedName(nodes.cards.innerHTML) !== "") process.exit(10);
press("f");
if (storage[gallery.FAVORITES_KEY]) process.exit(11);
press("ArrowDown");
if (focusedName(nodes.cards.innerHTML) !== first) process.exit(12);
press("f", {}, { ctrlKey: true });
if (storage[gallery.FAVORITES_KEY]) process.exit(13);
press("ArrowDown");
if (focusedName(nodes.cards.innerHTML) !== second) process.exit(14);
press("ArrowUp");
if (focusedName(nodes.cards.innerHTML) !== first) process.exit(15);
press("ArrowUp");
if (focusedName(nodes.cards.innerHTML) !== last.name) process.exit(16);
for (const tagName of ["BUTTON", "A", "SUMMARY", "SELECT"]) {
  const native = press("Enter", {tagName: "SPAN", parentNode: {tagName}});
  if (opened.length || native.prevented) throw new Error("Enter hijacked: " + tagName);
}
const entered = press("Enter");
if (doc.defaultView.opened !== last.url) process.exit(17);
if (opened[0] !== last.url) process.exit(18);
press("f");
press("Enter", null, {repeat: true});
press("f", null, {repeat: true});
if (opened.length !== 1) throw Error("repeated Enter opened another card");
const saved = JSON.parse(storage[gallery.FAVORITES_KEY]);
if (saved.length !== 1 || saved[0] !== last.name) process.exit(19);
if (!nodes.cards.innerHTML.includes('data-fav="' + last.name + '" aria-pressed="true"')) process.exit(20);
press("Escape");
if (focusedName(nodes.cards.innerHTML) !== "") process.exit(21);
const slash = press("/");
if (slash.prevented !== true || nodes.search.focused !== true) process.exit(22);
const typed = press("ArrowDown", nodes.search);
if (typed.prevented === true) process.exit(23);
if (focusedName(nodes.cards.innerHTML) !== "") process.exit(24);
for (const composing of [{isComposing:true}, {keyCode:229}]) {
  const cancel = press("Escape", nodes.search, composing);
  if (cancel.prevented || !nodes.search.focused) throw new Error("IME cancel blurred search");
}
const blur = press("Escape", nodes.search);
if (blur.prevented !== true || nodes.search.focused !== false) process.exit(25);
nodes["lang-toggle"].listeners.click();
if (nodes["kbd-hint"].textContent !== "Arrow keys move, Enter opens, F saves, / searches") process.exit(26);
if (entered.prevented === true) process.exit(27);
"""
    subprocess.check_call(["node", "-e", script], cwd=ROOT)


def test_export_favorites_json():
    script = r"""
const gallery = require("./js/gallery.js");
const exported = gallery.favoritesExport(["Skeleton", "missing", "Pico", "Skeleton"], gallery.PROJECTS);
if (exported.version !== 1 || exported.favorites.length !== 2) process.exit(1);
if (exported.favorites[0].name !== "Skeleton" || exported.favorites[1].name !== "Pico") process.exit(2);
if (exported.favorites[0].tag !== "css" || exported.favorites[0].url.indexOf("github.com/dhg/Skeleton") < 0) process.exit(3);
if (exported.favorites[0].badge !== "组件库") process.exit(4);
const empty = gallery.favoritesExport([], gallery.PROJECTS);
if (empty.version !== 1 || empty.favorites.length !== 0) process.exit(5);
if (gallery.favoritesExport(null, null).favorites.length !== 0) process.exit(6);
if (gallery.EXPORT_NAME !== "gallery-favorites.json") process.exit(7);

function element() {
  const attrs = {};
  const node = {
    attrs,
    href: "",
    download: "",
    value: "",
    hidden: true,
    textContent: "",
    innerHTML: "",
    className: "",
    children: [],
    listeners: {},
    clicked: false,
    setAttribute(key, value) { attrs[key] = value; },
    getAttribute(key) { return attrs[key]; },
    addEventListener(type, fn) { node.listeners[type] = fn; },
    appendChild(child) { node.children.push(child); },
    querySelectorAll() { return node.children; },
    click() { node.clicked = true; }
  };
  return node;
}
const ids = ["search", "filters", "cards", "empty", "count", "theme-toggle", "lang-toggle", "favorites-toggle", "sort-toggle", "share-filter", "share-note", "permalink", "kbd-hint", "export-favorites", "export-note", "eyebrow", "title", "lede", "search-label", "footer-link"];
const nodes = {};
ids.forEach((id) => { nodes[id] = element(); });
const created = [];
const storage = {};
storage[gallery.FAVORITES_KEY] = JSON.stringify(["Skeleton", "missing"]);
const blobs = [];
const doc = {
  location: { hash: "" },
  documentElement: element(),
  defaultView: {
    localStorage: {
      getItem(key) { return Object.prototype.hasOwnProperty.call(storage, key) ? storage[key] : null; },
      setItem(key, value) { storage[key] = value; }
    },
    matchMedia() { return { matches: false }; },
    Blob: function (parts, opts) { this.parts = parts; this.opts = opts; blobs.push(this); },
    URL: {
      createObjectURL() { return "blob:favorites"; },
      revokeObjectURL(url) { storage.revoked = url; }
    }
  },
  getElementById(id) { return nodes[id]; },
  createElement() { const node = element(); created.push(node); return node; }
};
gallery.mount(doc);
if (nodes["export-favorites"].textContent !== "导出收藏") process.exit(8);
nodes["export-favorites"].listeners.click();
const payload = JSON.parse(nodes["export-favorites"].getAttribute("data-export"));
if (payload.favorites.length !== 1 || payload.favorites[0].name !== "Skeleton") process.exit(9);
if (nodes["export-favorites"].getAttribute("data-filename") !== "gallery-favorites.json") process.exit(10);
if (nodes["export-note"].hidden !== false) process.exit(11);
if (nodes["export-note"].textContent !== "已导出 1 条收藏") process.exit(12);
if (blobs.length !== 1 || blobs[0].opts.type !== "application/json") process.exit(13);
if (blobs[0].parts[0] !== nodes["export-favorites"].getAttribute("data-export")) process.exit(14);
const link = created[created.length - 1];
if (link.download !== "gallery-favorites.json" || link.href !== "blob:favorites" || link.clicked !== true) process.exit(15);
if (storage.revoked !== "blob:favorites") process.exit(16);
nodes["lang-toggle"].listeners.click();
if (nodes["export-favorites"].textContent !== "Export favorites") process.exit(17);
if (nodes["export-note"].textContent !== "Exported 1 favorites") process.exit(18);
nodes.cards.listeners.click({ target: { getAttribute(key) { return key === "data-fav" ? "Skeleton" : null; } } });
nodes["export-favorites"].listeners.click();
const none = JSON.parse(nodes["export-favorites"].getAttribute("data-export"));
if (none.favorites.length !== 0) process.exit(19);
if (nodes["export-note"].textContent !== "Exported 0 favorites") process.exit(20);
"""
    subprocess.check_call(["node", "-e", script], cwd=ROOT)


def test_clear_filters_keeps_sort_and_favorites():
    script = r"""
const gallery = require("./js/gallery.js");
if (gallery.filtersActive(null) !== false) process.exit(1);
if (gallery.filtersActive({ tag: "all", query: "  ", favoritesOnly: false }) !== false) process.exit(2);
if (gallery.filtersActive({ tag: "css", query: "", favoritesOnly: false }) !== true) process.exit(3);
if (gallery.filtersActive({ tag: "all", query: "Pico", favoritesOnly: false }) !== true) process.exit(4);
if (gallery.filtersActive({ tag: "nope", query: "", favoritesOnly: true }) !== true) process.exit(5);
if (gallery.filtersActive({ tag: "all", query: "", favoritesOnly: false, sort: "name" }) !== false) process.exit(6);

function element() {
  const attrs = {};
  const node = {
    attrs,
    value: "",
    hidden: true,
    disabled: false,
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
const ids = ["search", "filters", "cards", "empty", "count", "theme-toggle", "lang-toggle", "favorites-toggle", "sort-toggle", "share-filter", "share-note", "permalink", "clear-filters", "eyebrow", "title", "lede", "search-label", "footer-link"];
const storage = {};
storage[gallery.SORT_KEY] = "name";
storage[gallery.FAVORITES_KEY] = JSON.stringify(["Pico"]);
const nodes = {};
ids.forEach((id) => { nodes[id] = element(); });
const doc = {
  location: {
    hash: "#tag=css&q=Pico&fav=1&sort=name",
    href: "https://example.com/gallery/index.html#tag=css&q=Pico&fav=1&sort=name"
  },
  documentElement: element(),
  defaultView: {
    localStorage: {
      getItem(key) { return Object.prototype.hasOwnProperty.call(storage, key) ? storage[key] : null; },
      setItem(key, value) { storage[key] = value; }
    },
    matchMedia() { return { matches: false }; },
    history: { replaceState() {} }
  },
  getElementById(id) { return nodes[id]; },
  createElement() { return element(); }
};
gallery.mount(doc);
if (nodes.search.value !== "Pico") process.exit(7);
if (nodes["clear-filters"].textContent !== "清除筛选") process.exit(8);
if (nodes["clear-filters"].disabled !== false) process.exit(9);
if (nodes["clear-filters"].getAttribute("aria-disabled") !== "false") process.exit(10);
if (!nodes.cards.innerHTML.includes("Pico")) process.exit(11);
if (nodes.cards.innerHTML.includes("Agency")) process.exit(12);
if (nodes["favorites-toggle"].getAttribute("aria-pressed") !== "true") process.exit(13);
nodes["clear-filters"].listeners.click();
if (nodes.search.value !== "") process.exit(14);
if (nodes.permalink.textContent !== "#sort=name") process.exit(15);
if (nodes["favorites-toggle"].getAttribute("aria-pressed") !== "false") process.exit(16);
if (nodes["sort-toggle"].getAttribute("aria-pressed") !== "true") process.exit(17);
if (storage[gallery.FAVORITES_KEY] !== JSON.stringify(["Pico"])) process.exit(18);
if (storage[gallery.SORT_KEY] !== "name") process.exit(19);
if (!nodes.cards.innerHTML.includes("Pico") || !nodes.cards.innerHTML.includes("Agency")) process.exit(20);
if (!nodes.cards.innerHTML.includes('data-fav="Pico" aria-pressed="true"')) process.exit(21);
if (nodes["clear-filters"].disabled !== true) process.exit(22);
if (nodes["clear-filters"].getAttribute("aria-disabled") !== "true") process.exit(23);
nodes["clear-filters"].listeners.click();
if (nodes.permalink.textContent !== "#sort=name") process.exit(24);
nodes.search.value = "没有这个项目zzz";
nodes.search.listeners.input();
if (nodes["clear-filters"].disabled !== false) process.exit(25);
if (nodes.empty.hidden !== false) process.exit(26);
nodes["clear-filters"].listeners.click();
if (nodes.search.value !== "") process.exit(27);
if (!nodes.cards.innerHTML.includes("Agency")) process.exit(28);
nodes["lang-toggle"].listeners.click();
if (nodes["clear-filters"].textContent !== "Clear filters") process.exit(29);
if (nodes["clear-filters"].disabled !== true) process.exit(30);

const idleNodes = {};
ids.forEach((id) => { idleNodes[id] = element(); });
const idle = {
  location: { hash: "" },
  documentElement: element(),
  defaultView: {
    localStorage: {
      getItem() { return null; },
      setItem() {}
    },
    matchMedia() { return { matches: false }; }
  },
  getElementById(id) { return idleNodes[id]; },
  createElement() { return element(); }
};
gallery.mount(idle);
if (idleNodes["clear-filters"].disabled !== true) process.exit(31);
if (idleNodes["clear-filters"].textContent !== "清除筛选") process.exit(32);
if (!idleNodes.cards.innerHTML.includes("Agency")) process.exit(33);
"""
    subprocess.check_call(["node", "-e", script], cwd=ROOT)


def test_density_compact_or_comfortable():
    css = (ROOT / "css" / "gallery.css").read_text(encoding="utf-8")
    assert ':root[data-density="compact"]' in css
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    assert 'id="density-toggle"' in html
    script = r"""
const gallery = require("./js/gallery.js");
if (gallery.nextDensity("comfortable") !== "compact") process.exit(1);
if (gallery.nextDensity("compact") !== "comfortable") process.exit(2);
if (gallery.nextDensity("wide") !== "compact") process.exit(3);
if (gallery.DENSITY_KEY !== "gallery-density") process.exit(4);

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
const ids = ["search", "filters", "cards", "empty", "count", "theme-toggle", "lang-toggle", "density-toggle", "eyebrow", "title", "lede", "search-label", "footer-link"];
function mountWith(storage) {
  const nodes = {};
  ids.forEach((id) => { nodes[id] = element(); });
  const doc = {
    location: { hash: "" },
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
  return { nodes, doc };
}
const fresh = mountWith({});
if (fresh.doc.documentElement.getAttribute("data-density") !== "comfortable") process.exit(5);
if (fresh.nodes["density-toggle"].textContent !== "紧凑") process.exit(6);
if (fresh.nodes["density-toggle"].getAttribute("aria-pressed") !== "false") process.exit(7);
fresh.nodes["density-toggle"].listeners.click();
if (fresh.doc.documentElement.getAttribute("data-density") !== "compact") process.exit(8);
if (fresh.nodes["density-toggle"].textContent !== "舒适") process.exit(9);
if (fresh.nodes["density-toggle"].getAttribute("aria-pressed") !== "true") process.exit(10);
const storage = {};
storage[gallery.DENSITY_KEY] = "compact";
const restored = mountWith(storage);
if (restored.doc.documentElement.getAttribute("data-density") !== "compact") process.exit(11);
if (restored.nodes["density-toggle"].textContent !== "舒适") process.exit(12);
restored.nodes["lang-toggle"].listeners.click();
if (restored.nodes["density-toggle"].textContent !== "Comfortable") process.exit(13);
if (restored.doc.documentElement.lang !== "en") process.exit(14);
restored.nodes["density-toggle"].listeners.click();
if (storage[gallery.DENSITY_KEY] !== "comfortable") process.exit(15);
if (restored.nodes["density-toggle"].textContent !== "Compact") process.exit(16);
if (restored.doc.documentElement.getAttribute("data-density") !== "comfortable") process.exit(17);
"""
    subprocess.check_call(["node", "-e", script], cwd=ROOT)


def test_spotlight_picks_one_visible_card():
    css = (ROOT / "css" / "gallery.css").read_text(encoding="utf-8")
    assert ".card.spotlight" in css
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    assert 'id="spotlight"' in html
    script = r"""
const gallery = require("./js/gallery.js");
if (gallery.spotlightPick(0, 0) !== -1) process.exit(1);
if (gallery.spotlightPick(4, 0) !== 0) process.exit(2);
if (gallery.spotlightPick(4, 0.5) !== 2) process.exit(3);
if (gallery.spotlightPick(4, 0.99) !== 3) process.exit(4);
if (gallery.spotlightPick(4, 1) !== 0) process.exit(5);
if (gallery.spotlightPick(4, -0.2) !== 0) process.exit(6);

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
const ids = ["search", "filters", "cards", "empty", "count", "theme-toggle", "lang-toggle", "spotlight", "spotlight-note", "eyebrow", "title", "lede", "search-label", "footer-link"];
const nodes = {};
ids.forEach((id) => { nodes[id] = element(); });
let unit = 0;
const doc = {
  location: { hash: "#landing" },
  documentElement: element(),
  defaultView: {
    localStorage: { getItem() { return null; }, setItem() {} },
    matchMedia() { return { matches: false }; },
    randomUnit() { return unit; }
  },
  getElementById(id) { return nodes[id]; },
  createElement() { return element(); }
};
gallery.mount(doc);
const landing = gallery.PROJECTS.filter((item) => item.tag === "landing");
if (nodes.spotlight.textContent !== "随机一条") process.exit(7);
if (nodes["spotlight-note"].hidden !== true) process.exit(8);
nodes.spotlight.listeners.click();
if (nodes.cards.innerHTML.indexOf('class="card spotlight"') < 0) process.exit(9);
if (!nodes.cards.innerHTML.includes(landing[0].name)) process.exit(10);
if (nodes["spotlight-note"].textContent !== "正在看 " + landing[0].name) process.exit(11);
unit = 0.999;
nodes.spotlight.listeners.click();
const last = landing[landing.length - 1].name;
if (nodes["spotlight-note"].textContent !== "正在看 " + last) process.exit(12);
const spotAt = nodes.cards.innerHTML.indexOf('class="card spotlight"');
const nameAt = nodes.cards.innerHTML.indexOf(last);
if (spotAt < 0 || nameAt < spotAt) process.exit(13);
nodes.search.value = "没有这个项目zzz";
nodes.search.listeners.input();
if (nodes["spotlight-note"].hidden !== true) process.exit(14);
nodes.spotlight.listeners.click();
if (nodes["spotlight-note"].hidden !== false) process.exit(15);
if (nodes["spotlight-note"].textContent !== "当前没有可以点亮的卡片。") process.exit(16);
nodes["lang-toggle"].listeners.click();
if (nodes.spotlight.textContent !== "Spotlight") process.exit(17);
if (nodes["spotlight-note"].textContent !== "Nothing to spotlight.") process.exit(18);
nodes.search.value = "";
nodes.search.listeners.input();
if (nodes["spotlight-note"].hidden !== true) process.exit(19);
unit = 0;
nodes.spotlight.listeners.click();
if (nodes["spotlight-note"].textContent !== "Showing " + landing[0].name) process.exit(20);
"""
    subprocess.check_call(["node", "-e", script], cwd=ROOT)


def test_print_css_hides_chrome_and_shows_urls():
    css = (ROOT / "css" / "gallery.css").read_text(encoding="utf-8")
    start = css.find("@media print")
    assert start >= 0
    block = css[start:]
    assert ".toolbar" in block
    assert "display: none" in block
    assert "attr(href)" in block
    assert "break-inside: avoid" in block
    assert 'id="print-page"' in (ROOT / "index.html").read_text(encoding="utf-8")
    script = r"""
const gallery = require("./js/gallery.js");
let called = 0;
if (gallery.printPage(null) !== false) process.exit(1);
if (gallery.printPage({}) !== false) process.exit(2);
if (gallery.printPage({ print() { called += 1; } }) !== true || called !== 1) process.exit(3);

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
const ids = ["search", "filters", "cards", "empty", "count", "theme-toggle", "lang-toggle", "print-page", "eyebrow", "title", "lede", "search-label", "footer-link"];
const nodes = {};
ids.forEach((id) => { nodes[id] = element(); });
let prints = 0;
const doc = {
  location: { hash: "" },
  documentElement: element(),
  defaultView: {
    localStorage: { getItem() { return null; }, setItem() {} },
    matchMedia() { return { matches: false }; },
    print() { prints += 1; }
  },
  getElementById(id) { return nodes[id]; },
  createElement() { return element(); }
};
gallery.mount(doc);
if (nodes["print-page"].textContent !== "打印") process.exit(4);
nodes["print-page"].listeners.click();
if (prints !== 1) process.exit(5);
nodes["lang-toggle"].listeners.click();
if (nodes["print-page"].textContent !== "Print") process.exit(6);
nodes["print-page"].listeners.click();
if (prints !== 2) process.exit(7);
"""
    subprocess.check_call(["node", "-e", script], cwd=ROOT)


def test_recently_viewed_stays_local():
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    assert 'id="recent-list"' in html
    script = r"""
const gallery = require("./js/gallery.js");
if (gallery.RECENT_LIMIT !== 5) process.exit(1);
if (gallery.parseRecent("nope").length !== 0) process.exit(2);
if (gallery.parseRecent(JSON.stringify(["Skeleton", "nope", "Skeleton"])).join(",") !== "Skeleton") process.exit(3);
if (gallery.rememberRecent(["nope"], "missing").length !== 0) process.exit(4);
if (gallery.rememberRecent([], "Skeleton").join(",") !== "Skeleton") process.exit(5);
if (gallery.rememberRecent(["Skeleton"], "Pico").join(",") !== "Pico,Skeleton") process.exit(6);
if (gallery.rememberRecent(["Pico", "Skeleton"], "Skeleton").join(",") !== "Skeleton,Pico") process.exit(7);
const six = gallery.PROJECTS.slice(0, 6).map((item) => item.name);
let capped = [];
six.forEach((name) => { capped = gallery.rememberRecent(capped, name); });
if (capped.length !== 5 || capped[0] !== six[5] || capped.indexOf(six[0]) !== -1) process.exit(8);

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
function target(name, attr) {
  return {
    getAttribute(key) { return key === attr ? name : null; },
    parentNode: null
  };
}
const ids = ["search", "filters", "cards", "empty", "count", "theme-toggle", "lang-toggle", "recent", "recent-label", "recent-list", "eyebrow", "title", "lede", "search-label", "footer-link"];
const nodes = {};
ids.forEach((id) => { nodes[id] = element(); });
const storage = {};
storage[gallery.RECENT_KEY] = JSON.stringify(["Skeleton", "missing"]);
const doc = {
  location: { hash: "#css" },
  documentElement: element(),
  defaultView: {
    localStorage: {
      getItem(key) { return Object.prototype.hasOwnProperty.call(storage, key) ? storage[key] : null; },
      setItem(key, value) { storage[key] = value; }
    },
    matchMedia() { return { matches: false }; },
    open() {}
  },
  getElementById(id) { return nodes[id]; },
  createElement() { return element(); },
  addEventListener() {}
};
gallery.mount(doc);
if (nodes.recent.hidden !== false) process.exit(9);
if (!nodes["recent-list"].innerHTML.includes("Skeleton")) process.exit(10);
if (nodes["recent-list"].innerHTML.includes("missing")) process.exit(11);
if (nodes["recent-label"].textContent !== "最近看过") process.exit(12);
nodes.cards.listeners.click({ target: target("Pico", "data-open") });
const stored = JSON.parse(storage[gallery.RECENT_KEY]);
if (stored.join(",") !== "Pico,Skeleton") process.exit(13);
if (!nodes["recent-list"].innerHTML.includes("Pico")) process.exit(14);
nodes["recent-list"].listeners.click({ target: target("Skeleton", "data-open") });
if (JSON.parse(storage[gallery.RECENT_KEY]).join(",") !== "Skeleton,Pico") process.exit(15);
nodes["lang-toggle"].listeners.click();
if (nodes["recent-label"].textContent !== "Recently viewed") process.exit(16);
nodes.cards.listeners.click({ target: target("Bootstrap", "data-fav") });
if (JSON.parse(storage[gallery.RECENT_KEY]).join(",") !== "Skeleton,Pico") process.exit(17);
"""
    subprocess.check_call(["node", "-e", script], cwd=ROOT)


def test_import_favorites_json():
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    assert 'id="import-favorites"' in html
    assert 'id="import-file"' in html
    script = r"""
const gallery = require("./js/gallery.js");
const kept = gallery.favoritesImport('{"version":1,"favorites":[{"name":"Pico"},{"name":"nope"},{"name":"Skeleton"},"Skeleton"]}', ["Skeleton"]);
if (!kept.ok || kept.added !== 1 || kept.skipped !== 3 || kept.names.join(",") !== "Skeleton,Pico") process.exit(1);
const bad = gallery.favoritesImport("{", ["Pico"]);
if (bad.ok !== false || bad.names.join(",") !== "Pico" || bad.added !== 0) process.exit(2);
const empty = gallery.favoritesImport('{"version":1,"favorites":[]}', ["Pico"]);
if (!empty.ok || empty.added !== 0 || empty.skipped !== 0 || empty.names.join(",") !== "Pico") process.exit(3);
const namesOnly = gallery.favoritesImport('["Bootstrap"]', []);
if (!namesOnly.ok || namesOnly.names.join(",") !== "Bootstrap") process.exit(4);
if (gallery.favoritesImport(null, ["Pico"]).ok !== false) process.exit(5);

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
    clicked: false,
    setAttribute(key, value) { attrs[key] = value; },
    getAttribute(key) { return Object.prototype.hasOwnProperty.call(attrs, key) ? attrs[key] : null; },
    addEventListener(type, fn) { node.listeners[type] = fn; },
    appendChild(child) { node.children.push(child); },
    querySelectorAll() { return node.children; },
    click() { node.clicked = true; }
  };
  return node;
}
const ids = ["search", "filters", "cards", "empty", "count", "theme-toggle", "lang-toggle", "favorites-toggle", "import-favorites", "import-file", "import-note", "eyebrow", "title", "lede", "search-label", "footer-link"];
const nodes = {};
ids.forEach((id) => { nodes[id] = element(); });
const storage = {};
storage[gallery.FAVORITES_KEY] = JSON.stringify(["Skeleton"]);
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
if (nodes["import-favorites"].textContent !== "导入收藏") process.exit(6);
nodes["import-favorites"].listeners.click();
if (nodes["import-file"].clicked !== true) process.exit(7);
nodes["import-file"].setAttribute("data-import-text", "{");
nodes["import-file"].listeners.change();
if (nodes["import-note"].textContent !== "无法读取收藏文件。") process.exit(8);
if (storage[gallery.FAVORITES_KEY] !== JSON.stringify(["Skeleton"])) process.exit(9);
nodes["import-file"].setAttribute("data-import-text", JSON.stringify({ version: 1, favorites: [{ name: "Pico" }, { name: "nope" }, { name: "Skeleton" }] }));
nodes["import-file"].listeners.change();
if (JSON.parse(storage[gallery.FAVORITES_KEY]).join(",") !== "Skeleton,Pico") process.exit(10);
if (nodes["import-note"].textContent !== "已导入 1 条，跳过 2 条") process.exit(11);
if (!nodes.cards.innerHTML.includes('data-fav="Pico" aria-pressed="true"')) process.exit(12);
nodes["lang-toggle"].listeners.click();
if (nodes["import-favorites"].textContent !== "Import favorites") process.exit(13);
if (nodes["import-note"].textContent !== "Imported 1, skipped 2") process.exit(14);
"""
    subprocess.check_call(["node", "-e", script], cwd=ROOT)


def test_static_pages_load():
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    for marker in ('id="search"', 'id="filters"', 'id="theme-toggle"', 'id="lang-toggle"', 'id="favorites-toggle"', 'id="sort-toggle"', 'id="share-filter"', 'id="export-favorites"', 'id="clear-filters"', 'id="permalink"', 'id="kbd-hint"', 'id="cards"', 'src="js/gallery.js"', 'href="css/gallery.css"'):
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
        assert 'id="favorites-toggle"' in page
    finally:
        server.shutdown()


def test_favorites_stay_in_local_storage():
    script = r"""
const gallery = require("./js/gallery.js");
if (gallery.parseFavorites("nope").length !== 0) process.exit(1);
if (gallery.parseFavorites('{"a":1}').length !== 0) process.exit(2);
const parsed = gallery.parseFavorites(JSON.stringify(["Skeleton", "nope", "Skeleton", 1]));
if (parsed.length !== 1 || parsed[0] !== "Skeleton") process.exit(3);
const added = gallery.toggleFavorite(parsed, "Pico");
if (added.join(",") !== "Skeleton,Pico") process.exit(4);
const removed = gallery.toggleFavorite(added, "Skeleton");
if (removed.join(",") !== "Pico") process.exit(5);
if (gallery.toggleFavorite(removed, "not-a-project").join(",") !== "Pico") process.exit(6);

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
const ids = ["search", "filters", "cards", "empty", "count", "theme-toggle", "lang-toggle", "favorites-toggle", "eyebrow", "title", "lede", "search-label", "footer-link"];
const nodes = {};
ids.forEach((id) => { nodes[id] = element(); });
const storage = {};
storage[gallery.FAVORITES_KEY] = JSON.stringify(["Skeleton", "missing"]);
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
if (!nodes.cards.innerHTML.includes('data-fav="Skeleton" aria-pressed="true"')) process.exit(7);
if (!nodes.cards.innerHTML.includes('data-fav="Pico" aria-pressed="false"')) process.exit(8);
if (nodes.cards.innerHTML.includes("Agency")) process.exit(9);
if (nodes["favorites-toggle"].textContent !== "只看收藏") process.exit(10);
nodes["favorites-toggle"].listeners.click();
if (nodes["favorites-toggle"].getAttribute("aria-pressed") !== "true") process.exit(11);
if (!nodes.cards.innerHTML.includes("Skeleton")) process.exit(12);
if (nodes.cards.innerHTML.includes("Pico")) process.exit(13);
if (nodes.cards.innerHTML.includes("Bootstrap")) process.exit(14);
nodes.cards.listeners.click({ target: { getAttribute(key) { return key === "data-fav" ? "Skeleton" : null; } } });
const stored = JSON.parse(storage[gallery.FAVORITES_KEY]);
if (stored.length !== 0) process.exit(15);
if (nodes.empty.hidden !== false) process.exit(16);
if (nodes.empty.textContent !== "还没有收藏。") process.exit(17);
nodes["lang-toggle"].listeners.click();
if (nodes.empty.textContent !== "No favorites yet.") process.exit(18);
if (nodes["favorites-toggle"].textContent !== "Show all") process.exit(19);
nodes.cards.listeners.click({ target: { getAttribute(key) { return key === "data-fav" ? "Pico" : null; } } });
const again = JSON.parse(storage[gallery.FAVORITES_KEY]);
if (again.length !== 1 || again[0] !== "Pico") process.exit(20);
if (!nodes.cards.innerHTML.includes("Pico")) process.exit(21);
if (nodes.cards.innerHTML.includes("Skeleton")) process.exit(22);
if (!nodes.cards.innerHTML.includes(">Saved<")) process.exit(23);
if (nodes.empty.hidden !== true) process.exit(24);
nodes.cards.listeners.click({ target: { getAttribute() { return null; } } });
if (JSON.parse(storage[gallery.FAVORITES_KEY]).join(",") !== "Pico") process.exit(25);

const nodes2 = {};
ids.forEach((id) => { nodes2[id] = element(); });
const doc2 = {
  location: { hash: "#css" },
  documentElement: element(),
  defaultView: doc.defaultView,
  getElementById(id) { return nodes2[id]; },
  createElement() { return element(); }
};
gallery.mount(doc2);
if (!nodes2.cards.innerHTML.includes('data-fav="Pico" aria-pressed="true"')) process.exit(26);
if (!nodes2.cards.innerHTML.includes('data-fav="Skeleton" aria-pressed="false"')) process.exit(27);
if (nodes2["favorites-toggle"].getAttribute("aria-pressed") !== "false") process.exit(28);
"""
    subprocess.check_call(["node", "-e", script], cwd=ROOT)


def test_sort_by_name_or_catalog_order():
    script = r"""
const gallery = require("./js/gallery.js");
if (gallery.PROJECTS[0].name !== "Agency") process.exit(1);
if (gallery.nextSort("catalog") !== "name" || gallery.nextSort("name") !== "catalog") process.exit(2);
if (gallery.nextSort("updated") !== "name") process.exit(3);
const catalog = gallery.sortProjects(gallery.PROJECTS, "catalog").map((item) => item.name);
const updated = gallery.sortProjects(gallery.PROJECTS, "updated").map((item) => item.name);
if (catalog.join("|") !== gallery.PROJECTS.map((item) => item.name).join("|")) process.exit(4);
if (updated.join("|") !== catalog.join("|")) process.exit(5);
if (gallery.sortProjects(null, "name").length !== 0) process.exit(6);
const named = gallery.sortProjects(gallery.PROJECTS, "name");
if (gallery.PROJECTS[0].name !== "Agency") process.exit(7);
const names = named.map((item) => item.name);
const admin = names.indexOf("AdminLTE");
const agency = names.indexOf("Agency");
const seconds = names.indexOf("30 seconds of CSS");
if (admin < 0 || agency < 0 || admin > agency) process.exit(8);
if (seconds < 0 || seconds > agency) process.exit(9);
const again = gallery.sortProjects(named, "catalog").map((item) => item.name);
if (again.join("|") !== names.join("|")) process.exit(10);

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
function firstName(html) {
  const match = String(html).match(/<h2><a [^>]*>([^<]+)<\/a><\/h2>/);
  return match ? match[1] : "";
}
const ids = ["search", "filters", "cards", "empty", "count", "theme-toggle", "lang-toggle", "favorites-toggle", "sort-toggle", "eyebrow", "title", "lede", "search-label", "footer-link"];
function mountWith(storage) {
  const nodes = {};
  ids.forEach((id) => { nodes[id] = element(); });
  const doc = {
    location: { hash: "" },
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
  return nodes;
}
const storage = { [gallery.SORT_KEY]: "updated" };
const nodes = mountWith(storage);
if (firstName(nodes.cards.innerHTML) !== "Agency") process.exit(11);
if (nodes["sort-toggle"].textContent !== "按名称") process.exit(12);
if (nodes["sort-toggle"].getAttribute("aria-pressed") !== "false") process.exit(13);
nodes["sort-toggle"].listeners.click();
if (storage[gallery.SORT_KEY] !== "name") process.exit(14);
if (nodes["sort-toggle"].textContent !== "按收录") process.exit(15);
if (nodes["sort-toggle"].getAttribute("aria-pressed") !== "true") process.exit(16);
if (firstName(nodes.cards.innerHTML) !== names[0]) process.exit(17);
if (firstName(nodes.cards.innerHTML) === "Agency") process.exit(18);
nodes["lang-toggle"].listeners.click();
if (nodes["sort-toggle"].textContent !== "As listed") process.exit(19);
nodes["sort-toggle"].listeners.click();
if (storage[gallery.SORT_KEY] !== "catalog") process.exit(20);
if (firstName(nodes.cards.innerHTML) !== "Agency") process.exit(21);
if (nodes["sort-toggle"].textContent !== "By name") process.exit(22);
const restored = mountWith({ [gallery.SORT_KEY]: "name" });
if (restored["sort-toggle"].getAttribute("aria-pressed") !== "true") process.exit(23);
if (firstName(restored.cards.innerHTML) !== names[0]) process.exit(24);
if (restored["sort-toggle"].textContent !== "按名称" && restored["sort-toggle"].textContent !== "按收录") process.exit(25);
if (restored["sort-toggle"].textContent !== "按收录") process.exit(26);
"""
    subprocess.check_call(["node", "-e", script], cwd=ROOT)


def test_favorites_count_badge_ignores_unknown_and_duplicates():
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    css = (ROOT / "css" / "gallery.css").read_text(encoding="utf-8")
    assert 'id="favorites-count"' in html
    assert ".fav-count" in css
    script = r"""
const gallery = require("./js/gallery.js");
const projects = [{ name: "Pico" }, { name: "Skeleton" }];
if (gallery.favoritesCount(["Skeleton", "missing", "Pico", "Skeleton"], projects) !== 2) process.exit(1);
if (gallery.favoritesCount([], projects) !== 0) process.exit(2);
if (gallery.favoritesCount(null, null) !== 0) process.exit(3);

function element() {
  const attrs = {};
  const node = {
    attrs, value: "", hidden: true, textContent: "", innerHTML: "", className: "", children: [], listeners: {},
    setAttribute(key, value) { attrs[key] = value; },
    getAttribute(key) { return attrs[key]; },
    addEventListener(type, fn) { node.listeners[type] = fn; },
    appendChild(child) { node.children.push(child); },
    querySelectorAll() { return node.children; }
  };
  return node;
}
const ids = ["search", "filters", "cards", "empty", "count", "theme-toggle", "lang-toggle", "favorites-toggle", "favorites-count", "eyebrow", "title", "lede", "search-label", "footer-link"];
const storage = {};
storage[gallery.FAVORITES_KEY] = JSON.stringify(["Skeleton", "nope", "Pico", "Skeleton"]);
const nodes = {};
ids.forEach((id) => { nodes[id] = element(); });
const doc = {
  location: { hash: "", href: "https://example.com/index.html", origin: "https://example.com", pathname: "/index.html" },
  documentElement: element(),
  defaultView: {
    localStorage: {
      getItem(key) { return Object.prototype.hasOwnProperty.call(storage, key) ? storage[key] : null; },
      setItem(key, value) { storage[key] = value; }
    },
    matchMedia() { return { matches: false }; },
    history: { replaceState() {} }
  },
  getElementById(id) { return nodes[id]; },
  createElement() { return element(); }
};
gallery.mount(doc);
if (nodes["favorites-count"].textContent !== "2") process.exit(4);
if (nodes["favorites-count"].getAttribute("aria-label") !== "已收藏 2 条") process.exit(5);
nodes["lang-toggle"].listeners.click();
if (nodes["favorites-count"].textContent !== "2") process.exit(6);
if (nodes["favorites-count"].getAttribute("aria-label") !== "2 favorites saved") process.exit(7);
"""
    subprocess.check_call(["node", "-e", script], cwd=ROOT)


def test_card_size_slider_stays_local():
    css = (ROOT / "css" / "gallery.css").read_text(encoding="utf-8")
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    assert "--card-min" in css
    assert "minmax(var(--card-min, 260px), 1fr)" in css
    assert 'id="card-size"' in html
    compact = css.split(':root[data-density="compact"] #cards', 1)[1].split("}", 1)[0]
    assert "grid-template-columns" not in compact
    script = r"""
const gallery = require("./js/gallery.js");
if (gallery.CARD_SIZE_KEY !== "gallery-card-size") process.exit(1);
if (gallery.clampCardSize(260) !== 260) process.exit(2);
if (gallery.clampCardSize(180) !== 180 || gallery.clampCardSize(400) !== 400) process.exit(3);
if (gallery.clampCardSize(100) !== 180 || gallery.clampCardSize(999) !== 400) process.exit(4);
if (gallery.clampCardSize("nope") !== 260 || gallery.clampCardSize(null) !== 180) process.exit(5);
if (gallery.clampCardSize(265) !== 260 || gallery.clampCardSize(270) !== 280) process.exit(6);

function element() {
  const attrs = {};
  const node = {
    attrs, value: "", hidden: true, textContent: "", innerHTML: "", className: "", children: [], listeners: {},
    style: { props: {}, setProperty(key, value) { node.style.props[key] = value; } },
    setAttribute(key, value) { attrs[key] = value; },
    getAttribute(key) { return attrs[key]; },
    addEventListener(type, fn) { node.listeners[type] = fn; },
    appendChild(child) { node.children.push(child); },
    querySelectorAll() { return node.children; }
  };
  return node;
}
const ids = ["search", "filters", "cards", "empty", "count", "theme-toggle", "lang-toggle", "density-toggle", "card-size", "card-size-label", "eyebrow", "title", "lede", "search-label", "footer-link"];
function mountWith(storage) {
  const nodes = {};
  ids.forEach((id) => { nodes[id] = element(); });
  const doc = {
    location: { hash: "" },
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
  return { nodes, doc };
}
const fresh = mountWith({});
if (fresh.doc.documentElement.getAttribute("data-card-size") !== "260") process.exit(7);
if (fresh.doc.documentElement.style.props["--card-min"] !== "260px") process.exit(8);
if (fresh.nodes["card-size"].value !== "260") process.exit(9);
if (fresh.nodes["card-size-label"].textContent !== "卡片宽度") process.exit(10);
fresh.nodes["card-size"].value = "320";
fresh.nodes["card-size"].listeners.input();
if (fresh.doc.documentElement.getAttribute("data-card-size") !== "320") process.exit(11);
if (fresh.nodes["card-size"].getAttribute("aria-valuenow") !== "320") process.exit(12);
fresh.nodes["density-toggle"].listeners.click();
if (fresh.doc.documentElement.getAttribute("data-density") !== "compact") process.exit(13);
if (fresh.doc.documentElement.getAttribute("data-card-size") !== "320") process.exit(14);
fresh.nodes["lang-toggle"].listeners.click();
if (fresh.nodes["card-size-label"].textContent !== "Card width") process.exit(15);
if (fresh.doc.documentElement.getAttribute("data-card-size") !== "320") process.exit(16);
const restored = mountWith({ [gallery.CARD_SIZE_KEY]: "400" });
if (restored.doc.documentElement.getAttribute("data-card-size") !== "400") process.exit(17);
if (restored.nodes["card-size"].value !== "400") process.exit(18);
restored.nodes["card-size"].value = "50";
restored.nodes["card-size"].listeners.input();
if (restored.doc.documentElement.getAttribute("data-card-size") !== "180") process.exit(19);
"""
    subprocess.check_call(["node", "-e", script], cwd=ROOT)


def test_copy_card_link_uses_repository_url():
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    css = (ROOT / "css" / "gallery.css").read_text(encoding="utf-8")
    assert 'id="copy-note"' in html
    assert ".copy-link" in css
    print_block = css[css.find("@media print"):]
    assert ".copy-link" in print_block
    script = r"""
const gallery = require("./js/gallery.js");
const skeleton = gallery.PROJECTS.find((item) => item.name === "Skeleton");
if (gallery.cardUrl("Skeleton") !== skeleton.url) process.exit(1);
if (gallery.cardUrl("missing") !== "") process.exit(2);
if (gallery.copyTarget({ getAttribute(key) { return key === "data-copy" ? "Pico" : null; }, parentNode: null }) !== "Pico") process.exit(3);
if (gallery.copyTarget({ getAttribute() { return null; }, parentNode: null }) !== "") process.exit(4);

function element() {
  const attrs = {};
  const node = {
    attrs, value: "", hidden: true, textContent: "", innerHTML: "", className: "", children: [], listeners: {},
    setAttribute(key, value) { attrs[key] = value; },
    getAttribute(key) { return attrs[key]; },
    addEventListener(type, fn) { node.listeners[type] = fn; },
    appendChild(child) { node.children.push(child); },
    querySelectorAll() { return node.children; }
  };
  return node;
}
const ids = ["search", "filters", "cards", "empty", "count", "theme-toggle", "lang-toggle", "copy-note", "recent", "recent-list", "eyebrow", "title", "lede", "search-label", "footer-link"];
const nodes = {};
ids.forEach((id) => { nodes[id] = element(); });
const storage = {};
const doc = {
  location: { hash: "#css" },
  documentElement: element(),
  defaultView: {
    localStorage: {
      getItem(key) { return Object.prototype.hasOwnProperty.call(storage, key) ? storage[key] : null; },
      setItem(key, value) { storage[key] = value; }
    },
    matchMedia() { return { matches: false }; },
    navigator: { clipboard: { writeText(value) { storage.copied = value; } } }
  },
  getElementById(id) { return nodes[id]; },
  createElement() { return element(); }
};
gallery.mount(doc);
if (!nodes.cards.innerHTML.includes('data-copy="Skeleton"')) process.exit(5);
if (!nodes.cards.innerHTML.includes(">复制链接<")) process.exit(6);
nodes.cards.listeners.click({ target: { getAttribute(key) { return key === "data-copy" ? "missing" : null; }, parentNode: null } });
if (storage.copied) process.exit(7);
if (nodes["copy-note"].hidden !== true) process.exit(8);
if (storage[gallery.RECENT_KEY]) process.exit(9);
nodes.cards.listeners.click({ target: { getAttribute(key) { return key === "data-copy" ? "Skeleton" : null; }, parentNode: null } });
if (storage.copied !== skeleton.url) process.exit(10);
if (nodes["copy-note"].textContent !== "已复制 Skeleton 的链接") process.exit(11);
if (storage[gallery.RECENT_KEY]) process.exit(12);
if (storage[gallery.FAVORITES_KEY]) process.exit(13);
nodes["lang-toggle"].listeners.click();
if (nodes["copy-note"].textContent !== "Copied the link for Skeleton") process.exit(14);
if (!nodes.cards.innerHTML.includes(">Copy link<")) process.exit(15);
const copyClick = name => nodes.cards.listeners.click({ target: { getAttribute: key => key === "data-copy" ? name : null } });
const fallback = (url) => "Copy this link manually: " + url;
const clip = doc.defaultView.navigator;
clip.clipboard = undefined;
copyClick("Pico");
if (nodes["copy-note"].textContent !== fallback(gallery.cardUrl("Pico"))) process.exit(20);
clip.clipboard = { writeText() { throw new Error("blocked"); } };
copyClick("Skeleton");
if (nodes["copy-note"].textContent !== fallback(skeleton.url)) process.exit(21);
(async function () {
  let firstResolve, secondReject;
  clip.clipboard.writeText = () => new Promise(r => { firstResolve = r; });
  copyClick("Skeleton");
  if (!nodes["copy-note"].hidden) process.exit(22);
  clip.clipboard.writeText = () => new Promise((_r, reject) => { secondReject = reject; });
  copyClick("Pico");
  secondReject(new Error("not allowed"));
  await Promise.resolve();
  firstResolve();
  await Promise.resolve();
  if (nodes["copy-note"].textContent !== fallback(gallery.cardUrl("Pico"))) process.exit(23);
  clip.clipboard.writeText = () => Promise.resolve();
  copyClick("Skeleton");
  await Promise.resolve();
  if (nodes["copy-note"].textContent !== "Copied the link for Skeleton") process.exit(24);
})().catch(e => { console.error(e); process.exit(25); });

"""
    subprocess.check_call(["node", "-e", script], cwd=ROOT)


def test_shuffle_order_is_stable_until_sort():
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    assert 'id="shuffle"' in html
    script = r"""
const gallery = require("./js/gallery.js");
const catalog = gallery.PROJECTS.map((item) => item.name).join("|");
const once = gallery.shuffleProjects(gallery.PROJECTS, 1).map((item) => item.name).join("|");
const twice = gallery.shuffleProjects(gallery.PROJECTS, 1).map((item) => item.name).join("|");
if (once === catalog) process.exit(1);
if (once !== twice) process.exit(2);
if (gallery.shuffleProjects(gallery.PROJECTS, 0).map((item) => item.name).join("|") !== catalog) process.exit(3);
if (gallery.shuffleProjects(null, 1).length !== 0) process.exit(4);
const other = gallery.shuffleProjects(gallery.PROJECTS, 2).map((item) => item.name).join("|");
if (other === once) process.exit(5);

function element() {
  const attrs = {};
  const node = {
    attrs, value: "", hidden: true, textContent: "", innerHTML: "", className: "", children: [], listeners: {},
    setAttribute(key, value) { attrs[key] = value; },
    getAttribute(key) { return attrs[key]; },
    addEventListener(type, fn) { node.listeners[type] = fn; },
    appendChild(child) { node.children.push(child); },
    querySelectorAll() { return node.children; }
  };
  return node;
}
function firstName(html) {
  const match = String(html).match(/<h2><a [^>]*>([^<]+)<\/a><\/h2>/);
  return match ? match[1] : "";
}
const landing = gallery.PROJECTS.filter((item) => item.tag === "landing");
const ids = ["search", "filters", "cards", "empty", "count", "theme-toggle", "lang-toggle", "sort-toggle", "shuffle", "shuffle-note", "eyebrow", "title", "lede", "search-label", "footer-link"];
const nodes = {};
ids.forEach((id) => { nodes[id] = element(); });
let unit = 0;
const storage = {};
const doc = {
  location: { hash: "#landing" },
  documentElement: element(),
  defaultView: {
    localStorage: {
      getItem(key) { return Object.prototype.hasOwnProperty.call(storage, key) ? storage[key] : null; },
      setItem(key, value) { storage[key] = value; }
    },
    matchMedia() { return { matches: false }; },
    randomUnit() { return unit; }
  },
  getElementById(id) { return nodes[id]; },
  createElement() { return element(); }
};
gallery.mount(doc);
if (nodes.shuffle.textContent !== "打乱") process.exit(6);
if (nodes.shuffle.getAttribute("aria-pressed") !== "false") process.exit(7);
if (firstName(nodes.cards.innerHTML) !== landing[0].name) process.exit(8);
nodes.shuffle.listeners.click();
const shuffled = gallery.shuffleProjects(landing, 1);
if (storage[gallery.SHUFFLE_KEY] !== "1") process.exit(9);
if (firstName(nodes.cards.innerHTML) !== shuffled[0].name) process.exit(10);
if (nodes["shuffle-note"].textContent !== "顺序已打乱") process.exit(11);
if (nodes.shuffle.getAttribute("aria-pressed") !== "true") process.exit(12);
unit = 0.5;
nodes.shuffle.listeners.click();
if (storage[gallery.SHUFFLE_KEY] === "1") process.exit(13);
if (firstName(nodes.cards.innerHTML) === shuffled[0].name && landing.length > 1) process.exit(14);
nodes["sort-toggle"].listeners.click();
if (storage[gallery.SHUFFLE_KEY] !== "") process.exit(15);
if (nodes.shuffle.getAttribute("aria-pressed") !== "false") process.exit(16);
if (firstName(nodes.cards.innerHTML) !== landing[0].name) process.exit(17);
nodes.search.value = "没有这个项目zzz";
nodes.search.listeners.input();
nodes.shuffle.listeners.click();
if (nodes["shuffle-note"].textContent !== "当前没有可以打乱的卡片。") process.exit(18);
nodes["lang-toggle"].listeners.click();
if (nodes.shuffle.textContent !== "Shuffle") process.exit(19);
if (nodes["shuffle-note"].textContent !== "Nothing to shuffle.") process.exit(20);
"""
    subprocess.check_call(["node", "-e", script], cwd=ROOT)


def test_hide_archived_keeps_favorites_and_hash():
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    assert 'id="hide-archived"' in html
    script = r"""
const gallery = require("./js/gallery.js");
if (gallery.ARCHIVED.join(",") !== "particles.js,Blur Admin,Gentelella 镜像维护版") process.exit(1);
if (gallery.isArchived({ name: "particles.js" }) !== true) process.exit(2);
if (gallery.isArchived({ name: "AOS" }) !== false) process.exit(3);
if (gallery.isArchived(null) !== false) process.exit(4);
gallery.ARCHIVED.forEach((name) => {
  if (!gallery.PROJECTS.some((item) => item.name === name)) process.exit(5);
});

function element() {
  const attrs = {};
  const node = {
    attrs, value: "", hidden: true, textContent: "", innerHTML: "", className: "", children: [], listeners: {},
    setAttribute(key, value) { attrs[key] = value; },
    getAttribute(key) { return attrs[key]; },
    addEventListener(type, fn) { node.listeners[type] = fn; },
    appendChild(child) { node.children.push(child); },
    querySelectorAll() { return node.children; }
  };
  return node;
}
const ids = ["search", "filters", "cards", "empty", "count", "theme-toggle", "lang-toggle", "hide-archived", "permalink", "favorites-toggle", "eyebrow", "title", "lede", "search-label", "footer-link"];
const nodes = {};
ids.forEach((id) => { nodes[id] = element(); });
const storage = {};
storage[gallery.FAVORITES_KEY] = JSON.stringify(["particles.js", "AOS"]);
const replaced = [];
const doc = {
  location: { hash: "#motion", href: "https://example.com/index.html#motion" },
  documentElement: element(),
  defaultView: {
    localStorage: {
      getItem(key) { return Object.prototype.hasOwnProperty.call(storage, key) ? storage[key] : null; },
      setItem(key, value) { storage[key] = value; }
    },
    matchMedia() { return { matches: false }; },
    history: { replaceState(_s, _t, url) { replaced.push(url); } }
  },
  getElementById(id) { return nodes[id]; },
  createElement() { return element(); }
};
gallery.mount(doc);
if (nodes["hide-archived"].textContent !== "隐藏归档") process.exit(6);
if (nodes["hide-archived"].getAttribute("aria-pressed") !== "false") process.exit(7);
if (!nodes.cards.innerHTML.includes("particles.js")) process.exit(8);
if (!nodes.cards.innerHTML.includes("AOS")) process.exit(9);
const total = gallery.PROJECTS.length;
const motion = gallery.PROJECTS.filter((item) => item.tag === "motion").length;
if (nodes.count.textContent !== "显示 " + motion + " / " + total) process.exit(10);
nodes["hide-archived"].listeners.click();
if (storage[gallery.HIDE_ARCHIVED_KEY] !== "1") process.exit(11);
if (nodes.cards.innerHTML.includes("particles.js")) process.exit(12);
if (nodes.cards.innerHTML.includes("Blur Admin")) process.exit(13);
if (!nodes.cards.innerHTML.includes("AOS")) process.exit(14);
if (!nodes.cards.innerHTML.includes('data-fav="AOS" aria-pressed="true"')) process.exit(15);
if (nodes.count.textContent !== "显示 " + (motion - 1) + " / " + (total - 3)) process.exit(16);
if (nodes.permalink.textContent !== "#tag=motion&sort=catalog") process.exit(17);
if (JSON.parse(storage[gallery.FAVORITES_KEY]).join(",") !== "particles.js,AOS") process.exit(18);
nodes["lang-toggle"].listeners.click();
if (nodes["hide-archived"].textContent !== "Show archived") process.exit(19);
nodes["hide-archived"].listeners.click();
if (storage[gallery.HIDE_ARCHIVED_KEY] !== "") process.exit(20);
if (nodes["hide-archived"].textContent !== "Hide archived") process.exit(21);
if (!nodes.cards.innerHTML.includes("particles.js")) process.exit(22);
const restoredNodes = {};
ids.forEach((id) => { restoredNodes[id] = element(); });
const restored = {
  location: { hash: "" },
  documentElement: element(),
  defaultView: doc.defaultView,
  getElementById(id) { return restoredNodes[id]; },
  createElement() { return element(); }
};
storage[gallery.HIDE_ARCHIVED_KEY] = "1";
gallery.mount(restored);
if (restoredNodes["hide-archived"].getAttribute("aria-pressed") !== "true") process.exit(23);
if (restoredNodes.cards.innerHTML.includes("Gentelella 镜像维护版")) process.exit(24);
"""
    subprocess.check_call(["node", "-e", script], cwd=ROOT)


def test_keyboard_help_overlay_blocks_other_keys():
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    css = (ROOT / "css" / "gallery.css").read_text(encoding="utf-8")
    assert 'id="kbd-help"' in html
    assert 'id="kbd-help-toggle"' in html
    assert "#kbd-help[hidden]" in css
    assert "#kbd-help" in css[css.find("@media print"):]
    script = r"""
const gallery = require("./js/gallery.js");

function element() {
  const attrs = {};
  const node = {
    attrs, id: "", value: "", hidden: true, textContent: "", innerHTML: "", className: "", children: [], listeners: {}, focused: false,
    setAttribute(key, value) { attrs[key] = value; },
    getAttribute(key) { return attrs[key]; },
    addEventListener(type, fn) { node.listeners[type] = fn; },
    appendChild(child) { node.children.push(child); },
    querySelectorAll() { return node.children; },
    focus() { node.focused = true; doc.activeElement = node; },
    blur() { node.focused = false; }
  };
  return node;
}
function focusedName(html) {
  const parts = String(html).split("<article ").slice(1);
  for (const part of parts) {
    if (part.indexOf('class="card kbd-on"') === 0) {
      const match = part.match(/<h2><a [^>]*>([^<]+)<\/a>/);
      return match ? match[1] : "";
    }
  }
  return "";
}
const landing = gallery.PROJECTS.filter((item) => item.tag === "landing");
const ids = ["search", "filters", "cards", "empty", "count", "theme-toggle", "lang-toggle", "kbd-hint", "kbd-help", "kbd-help-toggle", "kbd-help-title", "kbd-help-list", "kbd-help-close", "eyebrow", "title", "lede", "search-label", "footer-link"];
const nodes = {};
ids.forEach((id) => { nodes[id] = element(); });
nodes.search.id = "search";
const doc = {
  listeners: {},
  location: { hash: "#landing" },
  documentElement: element(),
  defaultView: {
    localStorage: { getItem() { return null; }, setItem() {} },
    matchMedia() { return { matches: false }; }
  },
  getElementById(id) { return nodes[id]; },
  createElement() { return element(); },
  addEventListener(type, fn) { doc.listeners[type] = fn; }
};
function press(key, target) {
  const event = { key, target: target || {}, prevented: false, preventDefault() { event.prevented = true; } };
  doc.listeners.keydown(event);
  return event;
}
gallery.mount(doc);
if (nodes["kbd-help"].hidden !== true) process.exit(1);
if (nodes["kbd-help-toggle"].textContent !== "快捷键") process.exit(2);
const trigger = element();
trigger.focus();
const opened = press("?");
if (doc.activeElement !== nodes["kbd-help-close"]) process.exit(20);
if (!press("Tab", nodes["kbd-help-close"]).prevented) process.exit(21);
if (press("Enter", nodes["kbd-help-close"]).prevented) process.exit(22);
if (press(" ", nodes["kbd-help-close"]).prevented) process.exit(23);
if (opened.prevented !== true || nodes["kbd-help"].hidden !== false) process.exit(3);
if (nodes["kbd-help-title"].textContent !== "快捷键") process.exit(4);
if (nodes["kbd-help-list"].innerHTML.indexOf("打开或关闭这张表") < 0) process.exit(5);
if (nodes["kbd-help-toggle"].getAttribute("aria-expanded") !== "true") process.exit(6);
const blocked = press("ArrowDown");
if (blocked.prevented !== true || focusedName(nodes.cards.innerHTML) !== "") process.exit(7);
press("Escape");
if (nodes["kbd-help"].hidden !== true || doc.activeElement !== trigger) process.exit(8);
press("ArrowDown");
if (focusedName(nodes.cards.innerHTML) !== landing[0].name) process.exit(9);
press("?");
press("Escape");
if (nodes["kbd-help"].hidden !== true) process.exit(10);
if (focusedName(nodes.cards.innerHTML) !== landing[0].name) process.exit(11);
const typed = press("?", nodes.search);
if (typed.prevented === true || nodes["kbd-help"].hidden !== true) process.exit(12);
nodes["kbd-help-toggle"].listeners.click();
if (nodes["kbd-help"].hidden !== false) process.exit(13);
nodes["kbd-help-close"].listeners.click();
if (nodes["kbd-help"].hidden !== true || doc.activeElement !== nodes["kbd-help-toggle"]) process.exit(14);
nodes["kbd-help-toggle"].listeners.click();
nodes["kbd-help"].listeners.click({ target: nodes["kbd-help"] });
if (nodes["kbd-help"].hidden !== true) process.exit(15);
nodes["kbd-help"].listeners.click({ target: {} });
if (nodes["kbd-help"].hidden !== true) process.exit(16);
nodes["lang-toggle"].listeners.click();
nodes["kbd-help-toggle"].listeners.click();
if (nodes["kbd-help-title"].textContent !== "Shortcuts") process.exit(17);
if (nodes["kbd-help-close"].textContent !== "Close") process.exit(18);
if (nodes["kbd-help-list"].innerHTML.indexOf("Open or close this list") < 0) process.exit(19);
"""
    subprocess.check_call(["node", "-e", script], cwd=ROOT)


def test_bulk_favorite_import_reuses_catalog_membership_index():
    script = r"""
const g = require('./js/gallery.js');
const names = g.PROJECTS.map(p => p.name);
let scans = 0;
g.PROJECTS.some = function (...args) {
  scans++;
  return Array.prototype.some.apply(this, args);
};
const input = names.concat(names, ["not in catalog"]);
const result = g.favoritesImport(JSON.stringify(input), []);
if (!result.ok || result.added !== names.length || result.skipped !== names.length + 1) process.exit(1);
if (JSON.stringify(result.names) !== JSON.stringify(names) || scans !== 0) process.exit(2);
"""
    subprocess.run(["node", "-e", script], cwd=ROOT, check=True)

def test_export_indexes_catalog_once_and_preserves_first_match_and_order():
    script = r"""
const { favoritesExport } = require('./js/gallery.js');
const assert = require('node:assert/strict');
let reads = 0;
const source = Array.from({length: 50}, (_, i) => ({
  get name() { reads++; return 'item' + i; }, use: i
}));
source.push(null, {name:'item2', use:'duplicate'}, {name:'constructor', use:'special'});
const result = favoritesExport(['item49', 'item2', 'item2', 'missing', 'constructor'], source);
assert.deepEqual(result.favorites.map(x => x.use), [49, 2, 'special']);
assert.ok(reads <= 60, 'catalog should be indexed once: ' + reads);
"""
    subprocess.run(["node", "-e", script], cwd=ROOT, check=True)
