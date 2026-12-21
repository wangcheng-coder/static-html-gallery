const PROJECTS = [
  {
    "name": "Agency",
    "use": "工作室、服务介绍，带导航、作品格和联系区",
    "look": "`dist/index.html`、`dist/css/styles.css`（源码在 `src/`）",
    "url": "https://github.com/StartBootstrap/startbootstrap-agency",
    "tag": "landing",
    "badge": "模板"
  },
  {
    "name": "Creative",
    "use": "更紧凑的作品展示单页",
    "look": "`dist/index.html`（源码在 `src/`）",
    "url": "https://github.com/StartBootstrap/startbootstrap-creative",
    "tag": "landing",
    "badge": "模板"
  },
  {
    "name": "Grayscale",
    "use": "全屏图片背景的单页",
    "look": "`dist/index.html`（源码在 `src/`）",
    "url": "https://github.com/StartBootstrap/startbootstrap-grayscale",
    "tag": "landing",
    "badge": "模板"
  },
  {
    "name": "New Age",
    "use": "应用下载、功能点介绍",
    "look": "`dist/index.html`（源码在 `src/`）",
    "url": "https://github.com/StartBootstrap/startbootstrap-new-age",
    "tag": "landing",
    "badge": "模板"
  },
  {
    "name": "Clean Blog",
    "use": "文章列表和文章页",
    "look": "`dist/index.html`（源码在 `src/`）",
    "url": "https://github.com/StartBootstrap/startbootstrap-clean-blog",
    "tag": "landing",
    "badge": "模板"
  },
  {
    "name": "Tourly",
    "use": "旅游目的地卡片和预订区",
    "look": "仓库根目录的 HTML 与 CSS",
    "url": "https://github.com/codewithsadee/tourly",
    "tag": "landing",
    "badge": "模板"
  },
  {
    "name": "Grilli",
    "use": "餐厅菜单和订座",
    "look": "仓库根目录的 HTML 与 CSS",
    "url": "https://github.com/codewithsadee/grilli",
    "tag": "landing",
    "badge": "模板"
  },
  {
    "name": "Tailwind Landing Page",
    "use": "用 Tailwind 写的产品落地页",
    "look": "`index.html`",
    "url": "https://github.com/tailwindtoolbox/Landing-Page",
    "tag": "landing",
    "badge": "模板"
  },
  {
    "name": "Cruip Tailwind landing",
    "use": "另一套 Tailwind 落地页结构",
    "look": "`app/page.tsx`，本地用 `pnpm dev`",
    "url": "https://github.com/cruip/tailwind-landing-page-template",
    "tag": "landing",
    "badge": "需要构建"
  },
  {
    "name": "Freelancer",
    "use": "自由职业者单页：技能、作品、联系",
    "look": "`dist/index.html`（源码在 `src/`）",
    "url": "https://github.com/StartBootstrap/startbootstrap-freelancer",
    "tag": "portfolio",
    "badge": "模板"
  },
  {
    "name": "vCard",
    "use": "侧边身份卡加内容区的个人页",
    "look": "仓库根目录 HTML",
    "url": "https://github.com/codewithsadee/vcard-personal-portfolio",
    "tag": "portfolio",
    "badge": "模板"
  },
  {
    "name": "Alexa",
    "use": "响应式作品集，分区明确",
    "look": "`index.html` 与对应 CSS",
    "url": "https://github.com/bedimcode/responsive-portfolio-website-Alexa",
    "tag": "portfolio",
    "badge": "模板"
  },
  {
    "name": "Dev Portfolio",
    "use": "开发者简历式单页",
    "look": "`src/pages/index.astro`",
    "url": "https://github.com/ryanfitzgerald/devportfolio",
    "tag": "portfolio",
    "badge": "需要构建"
  },
  {
    "name": "awesome-portfolio-websites",
    "use": "作品集清单，用来挑风格，不是单一模板",
    "look": "列表 README",
    "url": "https://github.com/smaranjitghose/awesome-portfolio-websites",
    "tag": "portfolio",
    "badge": "清单"
  },
  {
    "name": "developer-portfolios",
    "use": "真实开发者站点收集，用来看别人怎么排内容",
    "look": "README 里的站点列表",
    "url": "https://github.com/emmabostian/developer-portfolios",
    "tag": "portfolio",
    "badge": "清单"
  },
  {
    "name": "portfolio-ideas",
    "use": "按风格整理的作品集灵感",
    "look": "README",
    "url": "https://github.com/Evavic44/portfolio-ideas",
    "tag": "portfolio",
    "badge": "清单"
  },
  {
    "name": "SB Admin 2",
    "use": "Bootstrap 后台，页面种类多",
    "look": "`index.html`、`css/sb-admin-2.css`",
    "url": "https://github.com/StartBootstrap/startbootstrap-sb-admin-2",
    "tag": "admin",
    "badge": "模板"
  },
  {
    "name": "AdminLTE",
    "use": "完整的后台皮肤和大量示例页",
    "look": "`index.html`、`dist/`",
    "url": "https://github.com/ColorlibHQ/AdminLTE",
    "tag": "admin",
    "badge": "模板"
  },
  {
    "name": "Gentelella",
    "use": "另一套经典 Bootstrap 后台",
    "look": "`production/` 里的 HTML",
    "url": "https://github.com/ColorlibHQ/gentelella",
    "tag": "admin",
    "badge": "模板"
  },
  {
    "name": "Gentelella 镜像维护版",
    "use": "同上主题的另一个维护仓库，改之前先看哪边还在更新",
    "look": "`production/` 里的 HTML",
    "url": "https://github.com/puikinsh/gentelella",
    "tag": "admin",
    "badge": "模板"
  },
  {
    "name": "Adminator",
    "use": "更轻的后台壳",
    "look": "`src/` 或根目录入口 HTML",
    "url": "https://github.com/puikinsh/Adminator-admin-dashboard",
    "tag": "admin",
    "badge": "模板"
  },
  {
    "name": "Tabler",
    "use": "现在仍在更新的控制台界面",
    "look": "文档与 `core/`、示例页",
    "url": "https://github.com/tabler/tabler",
    "tag": "admin",
    "badge": "模板"
  },
  {
    "name": "Material Dashboard",
    "use": "Material 风格的卡片和图表页",
    "look": "示例 HTML",
    "url": "https://github.com/creativetimofficial/material-dashboard",
    "tag": "admin",
    "badge": "模板"
  },
  {
    "name": "Argon Dashboard",
    "use": "另一套 Creative Tim 后台皮肤",
    "look": "示例 HTML",
    "url": "https://github.com/creativetimofficial/argon-dashboard",
    "tag": "admin",
    "badge": "模板"
  },
  {
    "name": "Datta Able",
    "use": "Bootstrap 后台，侧栏和组件页齐",
    "look": "根目录 HTML",
    "url": "https://github.com/codedthemes/datta-able-bootstrap-dashboard",
    "tag": "admin",
    "badge": "模板"
  },
  {
    "name": "Blur Admin",
    "use": "Angular 时代的后台视觉，适合参考布局密度",
    "look": "README 里的运行方式",
    "url": "https://github.com/akveo/blur-admin",
    "tag": "admin",
    "badge": "需要构建"
  },
  {
    "name": "AOS",
    "use": "元素滚进视口时出现",
    "look": "README 的 HTML 属性",
    "url": "https://github.com/michalsnik/aos",
    "tag": "motion",
    "badge": "动效库"
  },
  {
    "name": "Animate.css",
    "use": "给元素加现成的进入、强调动画类名",
    "look": "README 的类名表",
    "url": "https://github.com/animate-css/animate.css",
    "tag": "motion",
    "badge": "动效库"
  },
  {
    "name": "fullPage.js",
    "use": "整屏翻页",
    "look": "示例 HTML",
    "url": "https://github.com/alvarotrigo/fullPage.js",
    "tag": "motion",
    "badge": "动效库"
  },
  {
    "name": "Swiper",
    "use": "轮播、卡片滑动",
    "look": "`demos/`",
    "url": "https://github.com/nolimits4web/swiper",
    "tag": "motion",
    "badge": "动效库"
  },
  {
    "name": "particles.js",
    "use": "背景粒子",
    "look": "README 的初始化示例",
    "url": "https://github.com/VincentGarreau/particles.js",
    "tag": "motion",
    "badge": "动效库"
  },
  {
    "name": "Locomotive Scroll",
    "use": "平滑滚动和基于滚动的位移",
    "look": "文档示例",
    "url": "https://github.com/locomotivemtl/locomotive-scroll",
    "tag": "motion",
    "badge": "动效库"
  },
  {
    "name": "Lenis",
    "use": "更轻的平滑滚动",
    "look": "README",
    "url": "https://github.com/darkroomengineering/lenis",
    "tag": "motion",
    "badge": "动效库"
  },
  {
    "name": "50 Projects 50 Days",
    "use": "五十个独立小页面：表单、动画、小工具",
    "look": "按天数分的目录，每个目录一个 `index.html`",
    "url": "https://github.com/bradtraversy/50projects50days",
    "tag": "practice",
    "badge": "模板"
  },
  {
    "name": "10 Projects in 1 Hour",
    "use": "十个更快的小页面",
    "look": "各项目目录",
    "url": "https://github.com/florinpop17/10-projects-1-hour",
    "tag": "practice",
    "badge": "模板"
  },
  {
    "name": "JavaScript Basic Projects",
    "use": "菜单、倒计时、滑块等基础交互",
    "look": "各项目目录的 `index.html`",
    "url": "https://github.com/john-smilga/javascript-basic-projects",
    "tag": "practice",
    "badge": "模板"
  },
  {
    "name": "30 seconds of CSS",
    "use": "一段一段能复制的 CSS 效果",
    "look": "`snippets/`",
    "url": "https://github.com/30-seconds/30-seconds-of-css",
    "tag": "practice",
    "badge": "片段"
  },
  {
    "name": "website-templates",
    "use": "大量静态模板合集，质量不齐，用来翻风格",
    "look": "按模板分的目录",
    "url": "https://github.com/learning-zone/website-templates",
    "tag": "practice",
    "badge": "合集"
  },
  {
    "name": "HTML5 Boilerplate",
    "use": "一个干净的 HTML 起点：目录、缓存、基础标签",
    "look": "`dist/index.html` 或文档指定的入口",
    "url": "https://github.com/h5bp/html5-boilerplate",
    "tag": "css",
    "badge": "组件库"
  },
  {
    "name": "Bootstrap",
    "use": "栅格、导航、卡片、表单",
    "look": "`site/` 文档，或从落地页模板反看类名",
    "url": "https://github.com/twbs/bootstrap",
    "tag": "css",
    "badge": "组件库"
  },
  {
    "name": "Bulma",
    "use": "只靠类名的 Flex 布局组件",
    "look": "文档里的示例 HTML",
    "url": "https://github.com/jgthms/bulma",
    "tag": "css",
    "badge": "组件库"
  },
  {
    "name": "Pico",
    "use": "几乎不写类名的语义化样式",
    "look": "README 的示例页",
    "url": "https://github.com/picocss/pico",
    "tag": "css",
    "badge": "组件库"
  },
  {
    "name": "Milligram",
    "use": "很小的一套基础样式",
    "look": "README",
    "url": "https://github.com/milligram/milligram",
    "tag": "css",
    "badge": "组件库"
  },
  {
    "name": "Skeleton",
    "use": "只有栅格和少量按钮、表单的轻量样式",
    "look": "README 和 `css/skeleton.css`",
    "url": "https://github.com/dhg/Skeleton",
    "tag": "css",
    "badge": "组件库"
  },
  {
    "name": "Pure",
    "use": "分模块的轻量 CSS",
    "look": "各模块 README",
    "url": "https://github.com/pure-css/pure",
    "tag": "css",
    "badge": "组件库"
  },
  {
    "name": "Normalize.css",
    "use": "只重置浏览器默认样式，不提供组件",
    "look": "README 和 `normalize.css`",
    "url": "https://github.com/necolas/normalize.css",
    "tag": "css",
    "badge": "组件库"
  },
  {
    "name": "DaisyUI",
    "use": "在 Tailwind 上加现成组件类",
    "look": "组件文档",
    "url": "https://github.com/saadeghi/daisyui",
    "tag": "css",
    "badge": "组件库"
  },
  {
    "name": "Flowbite",
    "use": "Tailwind 组件和示例页",
    "look": "示例 HTML",
    "url": "https://github.com/themesberg/flowbite",
    "tag": "css",
    "badge": "组件库"
  },
  {
    "name": "MDB UI Kit",
    "use": "Bootstrap 上的材料和示例页",
    "look": "示例目录",
    "url": "https://github.com/mdbootstrap/mdb-ui-kit",
    "tag": "css",
    "badge": "组件库"
  }
];

const PROJECT_NAMES = new Set(PROJECTS.map((project) => project.name));
const TAGS = ["all", "landing", "portfolio", "admin", "motion", "practice", "css"];
const ARCHIVED = ["particles.js", "Blur Admin", "Gentelella 镜像维护版"];

function isArchived(project) {
  return !!(project && ARCHIVED.indexOf(project.name) >= 0);
}

const COPY = {
  zh: {
    html: "zh-CN",
    eyebrow: "静态画廊",
    title: "好看的静态 HTML",
    lede: "按用途筛选、搜索项目，收藏条目，按名称或收录顺序排列，切换深色背景或中英文界面。卡片可以在紧凑和舒适两种密度之间切换，也可以随机点亮当前结果里的一张。卡片最小宽度可以用滑块从 180 调到 400，选择记在本机，紧凑密度只改内边距。每张卡片可以复制自己的仓库地址。可以打乱当前结果的顺序，再按名称或收录会回到原来的排序。可以藏起归档条目，选择记在本机。按 ? 可以打开快捷键说明。打印时只留下标题和卡片，并带上仓库地址。打开过的条目留在本机，最多五条。收藏 JSON 可以再导入，未知名称会跳过，已经在名单里的不重复。可以一次清除用途、关键词和只看收藏。地址栏会记下当前筛选，复制链接就能打开同一组结果。条目与各 Markdown 页一致，卡片链到原仓库。",
    favoritesOnly: "只看收藏",
    favoritesAll: "显示全部",
    starOn: "已收藏",
    starOff: "收藏",
    emptyFavorites: "还没有收藏。",
    searchLabel: "搜索项目",
    searchPlaceholder: "搜索项目、用途或地址",
    sortName: "按名称",
    sortCatalog: "按收录",
    filtersLabel: "按用途筛选",
    clearFilters: "清除筛选",
    tags: {
      all: "全部",
      landing: "落地页",
      portfolio: "作品集",
      admin: "后台",
      motion: "动效",
      practice: "练习",
      css: "骨架"
    },
    count: function (shown, total) { return "显示 " + shown + " / " + total; },
    empty: "没有符合条件的项目。",
    share: "复制筛选链接",
    exportFavorites: "导出收藏",
    exported: function (count) { return "已导出 " + count + " 条收藏"; },
    kbd: "方向键移动，回车打开，F 收藏，/ 搜索",
    themeToDark: "深色",
    themeToLight: "浅色",
    densityToCompact: "紧凑",
    densityToComfortable: "舒适",
    spotlight: "随机一条",
    spotlightLabel: function (name) { return "正在看 " + name; },
    spotlightEmpty: "当前没有可以点亮的卡片。",
    printPage: "打印",
    recentLabel: "最近看过",
    importFavorites: "导入收藏",
    imported: function (added, skipped) { return "已导入 " + added + " 条，跳过 " + skipped + " 条"; },
    importFailed: "无法读取收藏文件。",
    favoritesBadge: function (count) { return "已收藏 " + count + " 条"; },
    cardSize: "卡片宽度",
    shuffle: "打乱",
    shuffled: "顺序已打乱",
    shuffleEmpty: "当前没有可以打乱的卡片。",
    hideArchived: "隐藏归档",
    showArchived: "显示归档",
    helpToggle: "快捷键",
    helpTitle: "快捷键",
    helpClose: "关闭",
    shortcuts: [
      ["?", "打开或关闭这张表"],
      ["↑ ↓", "在当前结果里移动"],
      ["Enter", "打开当前卡片的仓库"],
      ["F", "收藏或取消"],
      ["/", "聚焦搜索"],
      ["Esc", "关闭这张表，或取消选中"]
    ],
    copyLink: "复制链接",
    manualCopy: function (url) { return "无法自动复制，请手动复制：" + url; },
    copiedCard: function (name) { return "已复制 " + name + " 的链接"; },
    look: "先看 ",
    footer: "返回目录说明"
  },
  en: {
    html: "en",
    eyebrow: "Static gallery",
    title: "Static HTML gallery",
    lede: "Filter by purpose, search projects, save favorites, sort by name or listed order, and switch the dark background or the interface language. Cards can switch between a compact density and a comfortable one, and a spotlight can pick one card from the current result. A slider sets the minimum card width from 180 to 400, and that choice stays on this browser. Compact density only changes padding. Each card can copy its own repository address. The current result can be shuffled, and sorting by name or listed order restores that sort. Archived entries can be hidden, and that choice stays on this browser. Press ? to open the shortcut list. Printing leaves the title and the cards, and each card shows its repository address. Opened entries stay on this browser, up to five. A favorites JSON file can be imported again; unknown names are skipped and names already saved are not repeated. One button clears the purpose, the keyword, and the favorites-only view. The address bar keeps the current filter, so the link reopens the same result. Entries match the Markdown pages. Cards link to the original repositories.",
    favoritesOnly: "Favorites",
    favoritesAll: "Show all",
    starOn: "Saved",
    starOff: "Save",
    emptyFavorites: "No favorites yet.",
    searchLabel: "Search projects",
    searchPlaceholder: "Search projects, uses, or URLs",
    sortName: "By name",
    sortCatalog: "As listed",
    filtersLabel: "Filter by purpose",
    clearFilters: "Clear filters",
    tags: {
      all: "All",
      landing: "Landing",
      portfolio: "Portfolio",
      admin: "Admin",
      motion: "Motion",
      practice: "Practice",
      css: "Skeleton"
    },
    count: function (shown, total) { return "Showing " + shown + " / " + total; },
    empty: "No projects match.",
    share: "Copy filter link",
    exportFavorites: "Export favorites",
    exported: function (count) { return "Exported " + count + " favorites"; },
    kbd: "Arrow keys move, Enter opens, F saves, / searches",
    themeToDark: "Dark",
    themeToLight: "Light",
    densityToCompact: "Compact",
    densityToComfortable: "Comfortable",
    spotlight: "Spotlight",
    spotlightLabel: function (name) { return "Showing " + name; },
    spotlightEmpty: "Nothing to spotlight.",
    printPage: "Print",
    recentLabel: "Recently viewed",
    importFavorites: "Import favorites",
    imported: function (added, skipped) { return "Imported " + added + ", skipped " + skipped; },
    importFailed: "Could not read the favorites file.",
    favoritesBadge: function (count) { return count + " favorites saved"; },
    cardSize: "Card width",
    shuffle: "Shuffle",
    shuffled: "Order shuffled",
    shuffleEmpty: "Nothing to shuffle.",
    hideArchived: "Hide archived",
    showArchived: "Show archived",
    helpToggle: "Shortcuts",
    helpTitle: "Shortcuts",
    helpClose: "Close",
    shortcuts: [
      ["?", "Open or close this list"],
      ["↑ ↓", "Move through the current result"],
      ["Enter", "Open the current card's repository"],
      ["F", "Save or remove a favorite"],
      ["/", "Focus search"],
      ["Esc", "Close this list, or clear the selection"]
    ],
    copyLink: "Copy link",
    manualCopy: function (url) { return "Copy this link manually: " + url; },
    copiedCard: function (name) { return "Copied the link for " + name; },
    look: "Start with ",
    footer: "Back to the index"
  }
};

function nextLang(current) {
  return current === "en" ? "zh" : "en";
}

const FAVORITES_KEY = "gallery-favorites";
const RECENT_KEY = "gallery-recent";
const RECENT_LIMIT = 5;

function parseFavorites(raw) {
  if (typeof raw !== "string" || !raw) {
    return [];
  }
  let data;
  try {
    data = JSON.parse(raw);
  } catch (error) {
    return [];
  }
  if (!Array.isArray(data)) {
    return [];
  }
  const seen = {};
  const names = [];
  data.forEach(function (item) {
    if (typeof item !== "string" || seen[item]) {
      return;
    }
    if (!PROJECT_NAMES.has(item)) {
      return;
    }
    seen[item] = true;
    names.push(item);
  });
  return names;
}

function parseRecent(raw) {
  return parseFavorites(raw).slice(0, RECENT_LIMIT);
}

function rememberRecent(names, name) {
  const current = Array.isArray(names) ? names.filter(function (item) {
    return typeof item === "string";
  }) : [];
  const known = [];
  const seen = {};
  current.forEach(function (item) {
    if (seen[item]) {
      return;
    }
    if (!PROJECT_NAMES.has(item)) {
      return;
    }
    seen[item] = true;
    known.push(item);
  });
  if (!PROJECT_NAMES.has(name)) {
    return known.slice(0, RECENT_LIMIT);
  }
  return [name].concat(known.filter(function (item) { return item !== name; })).slice(0, RECENT_LIMIT);
}

function toggleFavorite(names, name) {
  const current = Array.isArray(names) ? names.filter(function (item) { return typeof item === "string"; }) : [];
  if (!PROJECT_NAMES.has(name)) {
    return current;
  }
  const index = current.indexOf(name);
  if (index >= 0) {
    return current.slice(0, index).concat(current.slice(index + 1));
  }
  return current.concat([name]);
}

function openTarget(target) {
  let node = target;
  while (node) {
    if (node.getAttribute) {
      const name = node.getAttribute("data-open");
      if (name) {
        return name;
      }
    }
    node = node.parentNode || null;
  }
  return "";
}

function cardUrl(name) {
  for (let i = 0; i < PROJECTS.length; i += 1) {
    if (PROJECTS[i].name === name) {
      return PROJECTS[i].url;
    }
  }
  return "";
}

function copyTarget(target) {
  let node = target;
  while (node) {
    if (node.getAttribute) {
      const name = node.getAttribute("data-copy");
      if (name) {
        return name;
      }
    }
    node = node.parentNode || null;
  }
  return "";
}

function favoriteTarget(target) {
  let node = target;
  while (node) {
    if (node.getAttribute) {
      const name = node.getAttribute("data-fav");
      if (name) {
        return name;
      }
    }
    node = node.parentNode || null;
  }
  return "";
}

function visible(project, query, tag) {
  if (tag && tag !== "all" && project.tag !== tag) {
    return false;
  }
  const needle = String(query || "").trim().toLowerCase();
  if (!needle) {
    return true;
  }
  const haystack = [project.name, project.use, project.look, project.url, project.badge, englishBadge(project.badge), project.tag]
    .join("\n")
    .toLowerCase();
  return needle.split(/\s+/).every(function (term) { return haystack.indexOf(term) !== -1; });
}

function decodePart(value) {
  try {
    return decodeURIComponent(String(value || ""));
  } catch (error) {
    return String(value || "");
  }
}

function parseFilterHash(hash) {
  const raw = String(hash || "").replace(/^#/, "").trim();
  const state = { tag: "all", query: "", favoritesOnly: false, sort: "" };
  if (!raw) {
    return state;
  }
  if (raw.indexOf("=") < 0 && raw.indexOf("&") < 0) {
    if (TAGS.indexOf(raw) >= 0) {
      state.tag = raw;
    }
    return state;
  }
  raw.split("&").forEach(function (part) {
    if (!part) {
      return;
    }
    const eq = part.indexOf("=");
    const key = decodePart(eq >= 0 ? part.slice(0, eq) : part);
    const value = eq >= 0 ? decodePart(part.slice(eq + 1)) : "";
    if (key === "tag" && TAGS.indexOf(value) >= 0) {
      state.tag = value;
    } else if (key === "q") {
      state.query = value;
    } else if (key === "fav") {
      state.favoritesOnly = value === "1";
    } else if (key === "sort" && (value === "name" || value === "catalog")) {
      state.sort = value;
    }
  });
  return state;
}

function filtersActive(state) {
  const current = state || {};
  const tagOn = current.tag && current.tag !== "all" && TAGS.indexOf(current.tag) >= 0;
  const query = String(current.query || "").trim();
  return !!(tagOn || query || current.favoritesOnly);
}

function buildFilterHash(state) {
  const current = state || {};
  const parts = [];
  if (current.tag && current.tag !== "all" && TAGS.indexOf(current.tag) >= 0) {
    parts.push("tag=" + encodeURIComponent(current.tag));
  }
  const query = String(current.query || "").trim();
  if (query) {
    parts.push("q=" + encodeURIComponent(query));
  }
  if (current.favoritesOnly) {
    parts.push("fav=1");
  }
  if (current.sort === "name" || current.sort === "catalog") {
    parts.push("sort=" + current.sort);
  }
  return parts.length ? "#" + parts.join("&") : "";
}

function shareUrl(loc, state) {
  const hash = buildFilterHash(state);
  const location = loc || {};
  if (typeof location.href === "string" && location.href) {
    return location.href.split("#")[0] + hash;
  }
  const origin = location.origin && location.origin !== "null" ? location.origin : "";
  const path = typeof location.pathname === "string" ? location.pathname : "";
  if (origin || path) {
    return origin + path + hash;
  }
  return hash || "#";
}

function selectedTag(hash) {
  return parseFilterHash(hash).tag;
}

const EXPORT_NAME = "gallery-favorites.json";

function knownFavoriteNames(names) {
  const seen = {};
  const kept = [];
  const source = Array.isArray(names) ? names : [];
  source.forEach(function (item) {
    if (typeof item !== "string" || seen[item]) {
      return;
    }
    if (!PROJECT_NAMES.has(item)) {
      return;
    }
    seen[item] = true;
    kept.push(item);
  });
  return { seen: seen, names: kept };
}

function favoritesImport(raw, currentNames) {
  const base = knownFavoriteNames(currentNames);
  let data = raw;
  if (typeof raw === "string") {
    const text = raw.trim();
    if (!text) {
      return { ok: false, names: base.names, added: 0, skipped: 0 };
    }
    try {
      data = JSON.parse(text);
    } catch (error) {
      return { ok: false, names: base.names, added: 0, skipped: 0 };
    }
  }
  let rows = null;
  if (Array.isArray(data)) {
    rows = data;
  } else if (data && Array.isArray(data.favorites)) {
    rows = data.favorites;
  }
  if (!rows) {
    return { ok: false, names: base.names, added: 0, skipped: 0 };
  }
  let added = 0;
  let skipped = 0;
  rows.forEach(function (item) {
    const name = typeof item === "string" ? item : (item && typeof item.name === "string" ? item.name : "");
    if (!name || base.seen[name] || !PROJECT_NAMES.has(name)) {
      skipped += 1;
      return;
    }
    base.seen[name] = true;
    base.names.push(name);
    added += 1;
  });
  return { ok: true, names: base.names, added: added, skipped: skipped };
}

function favoritesCount(names, projects) {
  const known = new Set((projects || []).map(function (project) { return project.name; }));
  const seen = new Set();
  let count = 0;
  (names || []).forEach(function (name) {
    if (known.has(name) && !seen.has(name)) {
      seen.add(name);
      count += 1;
    }
  });
  return count;
}

function favoritesExport(names, projects) {
  const source = Array.isArray(projects) ? projects : [];
  const wanted = Array.isArray(names) ? names : [];
  const rows = [];
  const byName = new Map();
  if (wanted.length) {
    source.forEach(function (project) {
      if (!project) return;
      const name = project.name;
      if (!byName.has(name)) byName.set(name, project);
    });
  }
  wanted.forEach(function (name) {
    const project = byName.get(name);
    if (!project) {
      return;
    }
    byName.delete(name);
    rows.push({
      name: project.name,
      use: project.use,
      look: project.look,
      url: project.url,
      tag: project.tag,
      badge: project.badge
    });
  });
  return { version: 1, favorites: rows };
}

function focusStep(current, delta, count) {
  const total = Number(count) || 0;
  if (total <= 0) {
    return -1;
  }
  const step = delta < 0 ? -1 : 1;
  if (typeof current !== "number" || current < 0 || current >= total) {
    return step < 0 ? total - 1 : 0;
  }
  return (current + step + total) % total;
}

function fieldId(target) {
  if (!target) {
    return "";
  }
  if (target.id) {
    return String(target.id);
  }
  if (target.getAttribute) {
    return String(target.getAttribute("id") || "");
  }
  return "";
}

function typingInField(target) {
  const id = fieldId(target);
  if (id === "search") {
    return true;
  }
  const tagName = target && target.tagName ? String(target.tagName).toLowerCase() : "";
  return tagName === "input" || tagName === "textarea" || !!(target && target.isContentEditable);
}

function nextTheme(current) {
  return current === "dark" ? "light" : "dark";
}

const DENSITY_KEY = "gallery-density";
const CARD_SIZE_KEY = "gallery-card-size";
const CARD_SIZE_MIN = 180;
const CARD_SIZE_MAX = 400;
const CARD_SIZE_STEP = 20;
const CARD_SIZE_DEFAULT = 260;

function clampCardSize(value) {
  const n = Number(value);
  if (typeof n !== "number" || n !== n) {
    return CARD_SIZE_DEFAULT;
  }
  const stepped = Math.round(n / CARD_SIZE_STEP) * CARD_SIZE_STEP;
  if (stepped < CARD_SIZE_MIN) {
    return CARD_SIZE_MIN;
  }
  if (stepped > CARD_SIZE_MAX) {
    return CARD_SIZE_MAX;
  }
  return stepped;
}

function nextDensity(current) {
  return current === "compact" ? "comfortable" : "compact";
}

function printPage(view) {
  if (view && typeof view.print === "function") {
    view.print();
    return true;
  }
  return false;
}

function spotlightPick(count, randomUnit) {
  const total = Number(count) || 0;
  if (total <= 0) {
    return -1;
  }
  let unit = Number(randomUnit);
  if (!(unit >= 0) || unit >= 1) {
    unit = 0;
  }
  return Math.floor(unit * total);
}

const SORT_KEY = "gallery-sort";

function nextSort(current) {
  return current === "name" ? "catalog" : "name";
}

const SHUFFLE_KEY = "gallery-shuffle";
const HIDE_ARCHIVED_KEY = "gallery-hide-archived";

function shuffleProjects(projects, seed) {
  const rows = Array.isArray(projects) ? projects.slice() : [];
  let state = Number(seed) >>> 0;
  if (!state) {
    return rows;
  }
  function nextUnit() {
    state = (Math.imul(state, 1664525) + 1013904223) >>> 0;
    return state / 4294967296;
  }
  for (let i = rows.length - 1; i > 0; i -= 1) {
    const j = Math.floor(nextUnit() * (i + 1));
    const swap = rows[i];
    rows[i] = rows[j];
    rows[j] = swap;
  }
  return rows;
}

function sortProjects(projects, mode) {
  const rows = Array.isArray(projects) ? projects.slice() : [];
  if (mode !== "name") {
    return rows;
  }
  rows.sort(function (left, right) {
    const a = String(left && left.name || "");
    const b = String(right && right.name || "");
    return a.localeCompare(b, "en", { sensitivity: "base", numeric: true });
  });
  return rows;
}

function escapeHtml(value) {
  return String(value)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

const BADGE_CLASS = {
  "模板": "template",
  "需要构建": "build",
  "清单": "list",
  "合集": "collection",
  "片段": "snippet",
  "动效库": "motion",
  "组件库": "kit"
};

const ENGLISH_BADGES = {
  template: "Template", build: "Build required", list: "List", collection: "Collection",
  snippet: "Snippet", motion: "Animation library", kit: "Component kit"
};

function englishBadge(badge) {
  return ENGLISH_BADGES[BADGE_CLASS[badge]] || badge;
}

function mount(doc) {
  const search = doc.getElementById("search");
  const filters = doc.getElementById("filters");
  const cards = doc.getElementById("cards");
  const empty = doc.getElementById("empty");
  const count = doc.getElementById("count");
  const toggle = doc.getElementById("theme-toggle");
  const densityToggle = doc.getElementById("density-toggle");
  const spotlightButton = doc.getElementById("spotlight");
  const printButton = doc.getElementById("print-page");
  const recentBox = doc.getElementById("recent");
  const recentLabel = doc.getElementById("recent-label");
  const recentList = doc.getElementById("recent-list");
  const spotlightNote = doc.getElementById("spotlight-note");
  const langToggle = doc.getElementById("lang-toggle");
  const favToggle = doc.getElementById("favorites-toggle");
  const favoritesBadge = doc.getElementById("favorites-count");
  const sortToggle = doc.getElementById("sort-toggle");
  const shuffleButton = doc.getElementById("shuffle");
  const shuffleNote = doc.getElementById("shuffle-note");
  const hideArchivedButton = doc.getElementById("hide-archived");
  const shareButton = doc.getElementById("share-filter");
  const shareNote = doc.getElementById("share-note");
  const copyNote = doc.getElementById("copy-note");
  const exportButton = doc.getElementById("export-favorites");
  const importButton = doc.getElementById("import-favorites");
  const importFile = doc.getElementById("import-file");
  const importNote = doc.getElementById("import-note");
  const clearButton = doc.getElementById("clear-filters");
  const exportNote = doc.getElementById("export-note");
  const permalink = doc.getElementById("permalink");
  const kbdHint = doc.getElementById("kbd-hint");
  const helpToggle = doc.getElementById("kbd-help-toggle");
  const helpBox = doc.getElementById("kbd-help");
  const helpTitle = doc.getElementById("kbd-help-title");
  const helpList = doc.getElementById("kbd-help-list");
  const helpClose = doc.getElementById("kbd-help-close");
  const cardSizeInput = doc.getElementById("card-size");
  const cardSizeLabel = doc.getElementById("card-size-label");
  const rootEl = doc.documentElement;
  const openedWithHash = String(doc.location && doc.location.hash || "").replace(/^#/, "").trim() !== "";
  const parsedHash = parseFilterHash(doc.location && doc.location.hash);
  let tag = parsedHash.tag;
  let query = parsedHash.query;
  let lang = "zh";
  let sortMode = parsedHash.sort || (openedWithHash ? "catalog" : initialSort());
  let shuffleSeed = initialShuffle();
  let shuffleEmpty = false;
  let hideArchived = initialHideArchived();
  let helpOpen = false;
  let helpOpener = null;
  let favoritesOnly = parsedHash.favoritesOnly;
  let favorites = [];
  let recent = [];
  let density = initialDensity();
  let cardSize = initialCardSize();
  let spotlightName = "";
  let spotlightEmpty = false;
  let writtenHash = null;
  let shownNames = [];
  let activeIndex = -1;
  let activeName = "";
  let exportedCount = null;
  let cardCopy = null;
  let shareCopy = null;
  let importResult = null;
  try {
    favorites = parseFavorites(doc.defaultView.localStorage.getItem(FAVORITES_KEY));
    recent = parseRecent(doc.defaultView.localStorage.getItem(RECENT_KEY));
  } catch (error) {
    favorites = [];
    recent = [];
  }

  function setText(id, value) {
    const node = doc.getElementById(id);
    if (node) {
      node.textContent = value;
    }
  }

  function applyTheme(theme) {
    const chosen = theme === "dark" ? "dark" : "light";
    rootEl.setAttribute("data-theme", chosen);
    const copy = COPY[lang];
    if (toggle) {
      const dark = chosen === "dark";
      toggle.setAttribute("aria-pressed", dark ? "true" : "false");
      toggle.textContent = dark ? copy.themeToLight : copy.themeToDark;
    }
    try {
      doc.defaultView.localStorage.setItem("gallery-theme", chosen);
    } catch (error) {
      /* 隐私模式可能拒绝写入，页面仍切换当前主题。 */
    }
  }

  function initialTheme() {
    try {
      const saved = doc.defaultView.localStorage.getItem("gallery-theme");
      if (saved === "dark" || saved === "light") {
        return saved;
      }
    } catch (error) {
      /* 读不到已保存的主题时，跟随系统。 */
    }
    if (doc.defaultView.matchMedia && doc.defaultView.matchMedia("(prefers-color-scheme: dark)").matches) {
      return "dark";
    }
    return "light";
  }

  TAGS.forEach(function (key) {
    const button = doc.createElement("button");
    button.type = "button";
    button.setAttribute("data-tag", key);
    button.addEventListener("click", function () {
      tag = key;
      render();
    });
    filters.appendChild(button);
  });

  function render() {
    const copy = COPY[lang];
    const favoriteSet = new Set(favorites);
    const matched = PROJECTS.filter(function (project) {
      if (hideArchived && isArchived(project)) {
        return false;
      }
      if (favoritesOnly && !favoriteSet.has(project.name)) {
        return false;
      }
      return visible(project, query, tag);
    });
    const shown = shuffleSeed ? shuffleProjects(matched, shuffleSeed) : sortProjects(matched, sortMode);
    shownNames = shown.map(function (project) { return project.name; });
    if (spotlightName && shownNames.indexOf(spotlightName) < 0) {
      spotlightName = "";
    }
    if (shownNames.length > 0) {
      spotlightEmpty = false;
    }
    if (activeName && shownNames.indexOf(activeName) >= 0) {
      activeIndex = shownNames.indexOf(activeName);
    } else {
      activeIndex = -1;
      activeName = "";
    }
    if (sortToggle) {
      const named = sortMode === "name";
      sortToggle.textContent = named ? copy.sortCatalog : copy.sortName;
      sortToggle.setAttribute("aria-pressed", named ? "true" : "false");
    }
    if (shown.length > 0) {
      shuffleEmpty = false;
    }
    if (shuffleButton) {
      shuffleButton.textContent = copy.shuffle;
      shuffleButton.setAttribute("aria-pressed", shuffleSeed ? "true" : "false");
    }
    if (hideArchivedButton) {
      hideArchivedButton.textContent = hideArchived ? copy.showArchived : copy.hideArchived;
      hideArchivedButton.setAttribute("aria-pressed", hideArchived ? "true" : "false");
    }
    if (shuffleNote) {
      if (shuffleEmpty) {
        shuffleNote.hidden = false;
        shuffleNote.textContent = copy.shuffleEmpty;
      } else if (shuffleSeed && shown.length > 0) {
        shuffleNote.hidden = false;
        shuffleNote.textContent = copy.shuffled;
      } else {
        shuffleNote.hidden = true;
        shuffleNote.textContent = "";
      }
    }
    if (shareButton) {
      shareButton.textContent = copy.share;
    }
    if (exportButton) {
      exportButton.textContent = copy.exportFavorites;
    }
    if (importButton) {
      importButton.textContent = copy.importFavorites;
    }
    if (importNote && importResult) {
      importNote.hidden = false;
      importNote.textContent = importResult.ok ? copy.imported(importResult.added, importResult.skipped) : copy.importFailed;
    }
    if (clearButton) {
      clearButton.textContent = copy.clearFilters;
      const active = filtersActive({ tag: tag, query: query, favoritesOnly: favoritesOnly });
      clearButton.disabled = !active;
      clearButton.setAttribute("aria-disabled", active ? "false" : "true");
    }
    if (exportNote && exportedCount !== null) {
      exportNote.hidden = false;
      exportNote.textContent = copy.exported(exportedCount);
    }
    if (kbdHint) {
      kbdHint.textContent = copy.kbd;
    }
    if (helpToggle) {
      helpToggle.textContent = copy.helpToggle;
      helpToggle.setAttribute("aria-expanded", helpOpen ? "true" : "false");
    }
    if (helpTitle) {
      helpTitle.textContent = copy.helpTitle;
    }
    if (helpClose) {
      helpClose.textContent = copy.helpClose;
    }
    if (helpBox) {
      helpBox.hidden = !helpOpen;
    }
    if (helpList) {
      helpList.innerHTML = copy.shortcuts.map(function (row) {
        return "<li><kbd>" + escapeHtml(row[0]) + "</kbd> " + escapeHtml(row[1]) + "</li>";
      }).join("");
    }
    if (cardSizeLabel) {
      cardSizeLabel.textContent = copy.cardSize;
    }
    writeCardSize(cardSize);
    const compact = density === "compact";
    rootEl.setAttribute("data-density", compact ? "compact" : "comfortable");
    if (densityToggle) {
      densityToggle.textContent = compact ? copy.densityToComfortable : copy.densityToCompact;
      densityToggle.setAttribute("aria-pressed", compact ? "true" : "false");
    }
    if (spotlightButton) {
      spotlightButton.textContent = copy.spotlight;
    }
    if (printButton) {
      printButton.textContent = copy.printPage;
    }
    if (spotlightNote) {
      if (spotlightName) {
        spotlightNote.hidden = false;
        spotlightNote.textContent = copy.spotlightLabel(spotlightName);
      } else if (spotlightEmpty) {
        spotlightNote.hidden = false;
        spotlightNote.textContent = copy.spotlightEmpty;
      } else {
        spotlightNote.hidden = true;
        spotlightNote.textContent = "";
      }
    }
    const hash = buildFilterHash({ tag: tag, query: query, favoritesOnly: favoritesOnly, sort: sortMode });
    if (permalink) {
      permalink.textContent = hash || "#";
    }
    syncHash(hash);
    renderCopyNotes();
    if (favToggle) {
      favToggle.textContent = favoritesOnly ? copy.favoritesAll : copy.favoritesOnly;
      favToggle.setAttribute("aria-pressed", favoritesOnly ? "true" : "false");
    }
    if (favoritesBadge) {
      const saved = favoritesCount(favorites, PROJECTS);
      favoritesBadge.textContent = String(saved);
      favoritesBadge.setAttribute("aria-label", copy.favoritesBadge(saved));
    }
    filters.querySelectorAll("button").forEach(function (button) {
      const key = button.getAttribute("data-tag");
      const on = key === tag;
      button.textContent = copy.tags[key];
      button.className = on ? "on" : "";
      button.setAttribute("aria-pressed", on ? "true" : "false");
    });
    const countable = hideArchived ? PROJECTS.filter(function (project) { return !isArchived(project); }).length : PROJECTS.length;
    count.textContent = copy.count(shown.length, countable);
    if (recentLabel) {
      recentLabel.textContent = copy.recentLabel;
    }
    if (recentBox) {
      recentBox.hidden = recent.length === 0;
    }
    if (recentList) {
      recentList.innerHTML = recent.map(function (name) {
        const project = projectByName(name);
        if (!project) {
          return "";
        }
        return '<li><a href="' + escapeHtml(project.url) + '" data-open="' + escapeHtml(name) + '" target="_blank" rel="noopener noreferrer">' + escapeHtml(name) + "</a></li>";
      }).join("");
    }
    empty.hidden = shown.length !== 0;
    if (shown.length === 0 && favoritesOnly && !String(query || "").trim()) {
      empty.textContent = copy.emptyFavorites;
    } else {
      empty.textContent = copy.empty;
    }
    cards.innerHTML = shown.map(function (project, index) {
      const kind = BADGE_CLASS[project.badge] || "template";
      const saved = favoriteSet.has(project.name);
      const starText = saved ? copy.starOn : copy.starOff;
      const focused = project.name === activeName;
      const spot = project.name === spotlightName;
      const cardClass = "card" + (focused ? " kbd-on" : "") + (spot ? " spotlight" : "");
      return (
        '<article class="' + cardClass + '" data-card="' + index + '">' +
        '<div class="card-top"><h2><a href="' + escapeHtml(project.url) + '" data-open="' + escapeHtml(project.name) + '" target="_blank" rel="noopener noreferrer">' + escapeHtml(project.name) + "</a></h2>" +
        '<div class="marks"><button type="button" class="star" data-fav="' + escapeHtml(project.name) + '" aria-pressed="' + (saved ? "true" : "false") + '" aria-label="' + escapeHtml(starText + " " + project.name) + '">' + escapeHtml(starText) + "</button>" +
        '<button type="button" class="copy-link" data-copy="' + escapeHtml(project.name) + '">' + escapeHtml(copy.copyLink) + "</button>" +
        '<span class="badge ' + kind + '">' + escapeHtml(lang === "en" ? englishBadge(project.badge) : project.badge) + "</span></div></div>" +
        "<p>" + escapeHtml(project.use) + "</p>" +
        '<p class="look">' + escapeHtml(copy.look) + "<code>" + escapeHtml(project.look) + "</code></p>" +
        "</article>"
      );
    }).join("");
    if (cards && cards.querySelector && activeIndex >= 0) {
      const current = cards.querySelector('[data-card="' + activeIndex + '"]');
      if (current && current.focus) {
        current.focus();
      }
    }
  }

  function moveActive(delta) {
    activeIndex = focusStep(activeIndex, delta, shownNames.length);
    activeName = activeIndex >= 0 ? shownNames[activeIndex] : "";
    render();
  }

  function projectByName(name) {
    for (let i = 0; i < PROJECTS.length; i += 1) {
      if (PROJECTS[i].name === name) {
        return PROJECTS[i];
      }
    }
    return null;
  }

  function noteOpened(name) {
    if (!name) {
      return;
    }
    recent = rememberRecent(recent, name);
    try {
      doc.defaultView.localStorage.setItem(RECENT_KEY, JSON.stringify(recent));
    } catch (error) {
      /* 隐私模式可能拒绝写入，当前页面仍显示刚打开的条目。 */
    }
    render();
  }

  function openFocused() {
    const project = projectByName(activeName);
    const view = doc.defaultView;
    if (!project || !view) {
      return "";
    }
    view.opened = project.url;
    if (typeof view.open === "function") {
      view.open(project.url, "_blank", "noopener");
    }
    noteOpened(project.name);
    return project.url;
  }

  function favoriteFocused() {
    if (!activeName) {
      return;
    }
    favorites = toggleFavorite(favorites, activeName);
    try {
      doc.defaultView.localStorage.setItem(FAVORITES_KEY, JSON.stringify(favorites));
    } catch (error) {
      /* 隐私模式可能拒绝写入，当前页面仍切换收藏。 */
    }
    render();
  }

  function setHelpOpen(open, opener) {
    if (!helpBox || open === helpOpen) return;
    if (open) {
      helpOpener = opener && opener !== doc.body && typeof opener.focus === "function"
        ? opener : helpToggle;
    }
    helpOpen = open;
    helpBox.hidden = !open;
    if (helpToggle) helpToggle.setAttribute("aria-expanded", String(open));
    const target = open ? helpClose : helpOpener;
    if (target && typeof target.focus === "function") target.focus();
    if (!open) helpOpener = null;
  }

  function onKey(event) {
    const key = event && event.key ? event.key : "";
    if (event && (event.isComposing || event.keyCode === 229 || event.ctrlKey || event.metaKey || event.altKey)) {
      return;
    }
    if (helpOpen) {
      if (key === "Escape" || key === "?") {
        setHelpOpen(false);
      } else if (key === "Tab") {
        // The close button is currently the dialog's only focusable control.
        if (helpClose && helpClose.focus) helpClose.focus();
      } else if ((key === "Enter" || key === " ") && event.target === helpClose) {
        return; // Keep native keyboard activation of the button.
      } else if (!["ArrowDown", "ArrowUp", "Enter", "f", "F", "/"].includes(key)) {
        return;
      }
      if (event.preventDefault) event.preventDefault();
      return;
    }
    if (typingInField(event && event.target)) {
      if (key === "Escape" && search && search.blur) {
        search.blur();
        if (event.preventDefault) event.preventDefault();
      }
      return;
    }
    if (key === "?" && helpBox) {
      setHelpOpen(true, doc.activeElement);
      if (event.preventDefault) event.preventDefault();
      return;
    }
    if (key === "/") {
      if (search && search.focus) {
        search.focus();
      }
      if (event && event.preventDefault) {
        event.preventDefault();
      }
      return;
    }
    if (key === "ArrowDown" || key === "ArrowUp") {
      moveActive(key === "ArrowDown" ? 1 : -1);
      if (event && event.preventDefault) {
        event.preventDefault();
      }
      return;
    }
    if (key === "Enter") {
      // Tab focus may have moved away from the highlighted card.
      for (let node = event.target; node; node = node.parentNode) {
        if (["a", "button", "summary", "select"].includes(String(node.tagName || "").toLowerCase())) return;
      }
      // Holding a shortcut is one action; arrow navigation still repeats.
      if (!event.repeat) openFocused();
      return;
    }
    if (key === "f" || key === "F") {
      if (!event.repeat) favoriteFocused();
      return;
    }
    if (key === "Escape") {
      activeName = "";
      activeIndex = -1;
      render();
    }
  }

  function syncHash(hash) {
    if (!doc.location || doc.location.hash === undefined) {
      return;
    }
    const next = hash || "";
    if (writtenHash === next) {
      return;
    }
    writtenHash = next;
    const view = doc.defaultView;
    const href = doc.location.href;
    if (view && view.history && typeof view.history.replaceState === "function" && typeof href === "string" && href) {
      try {
        view.history.replaceState(null, "", href.split("#")[0] + next);
        return;
      } catch (error) {
        /* 有的页面地址不能替换，就直接改哈希。 */
      }
    }
    doc.location.hash = next;
  }

  function exportFavorites() {
    const payload = favoritesExport(favorites, PROJECTS);
    const text = JSON.stringify(payload, null, 2);
    exportedCount = payload.favorites.length;
    if (exportButton) {
      exportButton.setAttribute("data-export", text);
      exportButton.setAttribute("data-filename", EXPORT_NAME);
    }
    const view = doc.defaultView;
    if (view && typeof view.Blob === "function" && view.URL && typeof view.URL.createObjectURL === "function" && doc.createElement) {
      try {
        const blob = new view.Blob([text], { type: "application/json" });
        const url = view.URL.createObjectURL(blob);
        const link = doc.createElement("a");
        link.href = url;
        link.download = EXPORT_NAME;
        if (link.click) {
          link.click();
        }
        if (typeof view.URL.revokeObjectURL === "function") {
          view.URL.revokeObjectURL(url);
        }
      } catch (error) {
        /* 没有 Blob 时，导出内容仍留在按钮的 data-export 上。 */
      }
    }
    render();
    return text;
  }

  function renderCopyNotes() {
    const copy = COPY[lang];
    if (copyNote) {
      copyNote.hidden = !cardCopy || cardCopy.ok === null;
      copyNote.textContent = copyNote.hidden ? "" :
        (cardCopy.ok ? copy.copiedCard(cardCopy.name) : copy.manualCopy(cardCopy.url));
    }
    if (shareNote) {
      shareNote.hidden = !shareCopy || shareCopy.ok === null;
      shareNote.setAttribute("data-copied", shareCopy && shareCopy.ok ? "true" : "false");
      shareNote.textContent = shareNote.hidden ? "" :
        (shareCopy.ok ? shareCopy.url : copy.manualCopy(shareCopy.url));
    }
  }

  function writeLink(url, done) {
    try {
      const clipboard = doc.defaultView && doc.defaultView.navigator && doc.defaultView.navigator.clipboard;
      if (!clipboard || typeof clipboard.writeText !== "function") {
        done(false);
        return;
      }
      const result = clipboard.writeText(url);
      if (result && typeof result.then === "function") {
        result.then(() => done(true), () => done(false));
      } else {
        done(true);
      }
    } catch (error) {
      done(false);
    }
  }

  function publishCardLink(name) {
    const url = cardUrl(name);
    if (!url) return "";
    const attempt = { name, url, ok: null };
    cardCopy = attempt;
    renderCopyNotes();
    writeLink(url, (ok) => {
      if (cardCopy !== attempt) return;
      attempt.ok = ok;
      renderCopyNotes();
    });
    return url;
  }

  function publishShare() {
    const url = shareUrl(doc.location, { tag: tag, query: query, favoritesOnly: favoritesOnly, sort: sortMode });
    const attempt = { url, ok: null };
    shareCopy = attempt;
    renderCopyNotes();
    writeLink(url, (ok) => {
      if (shareCopy !== attempt) return;
      attempt.ok = ok;
      renderCopyNotes();
    });
    return url;
  }

  function applyLang(next) {
    lang = next === "en" ? "en" : "zh";
    const copy = COPY[lang];
    rootEl.lang = copy.html;
    setText("eyebrow", copy.eyebrow);
    setText("title", copy.title);
    setText("lede", copy.lede);
    setText("search-label", copy.searchLabel);
    setText("footer-link", copy.footer);
    if (search) {
      search.setAttribute("placeholder", copy.searchPlaceholder);
    }
    if (filters) {
      filters.setAttribute("aria-label", copy.filtersLabel);
    }
    if (langToggle) {
      langToggle.textContent = lang === "zh" ? "EN" : "中文";
      langToggle.setAttribute("aria-pressed", lang === "en" ? "true" : "false");
    }
    const chosen = rootEl.getAttribute("data-theme") === "dark" ? "dark" : "light";
    if (toggle) {
      toggle.textContent = chosen === "dark" ? copy.themeToLight : copy.themeToDark;
    }
    try {
      doc.defaultView.localStorage.setItem("gallery-lang", lang);
    } catch (error) {
      /* 隐私模式可能拒绝写入，当前页面仍使用刚选的语言。 */
    }
    render();
  }

  if (search && query) {
    search.value = query;
  }
  search.addEventListener("input", function () {
    query = search.value;
    render();
  });
  if (shareButton) {
    shareButton.addEventListener("click", function () {
      publishShare();
    });
  }
  if (exportButton) {
    exportButton.addEventListener("click", function () {
      exportFavorites();
    });
  }
  function applyImport(text) {
    importResult = favoritesImport(text, favorites);
    if (importResult.ok) {
      favorites = importResult.names;
      try {
        doc.defaultView.localStorage.setItem(FAVORITES_KEY, JSON.stringify(favorites));
      } catch (error) {
        /* 隐私模式可能拒绝写入，当前页面仍显示刚导入的收藏。 */
      }
    }
    render();
    return importResult;
  }
  if (importButton && importFile && importFile.click) {
    importButton.addEventListener("click", function () {
      importFile.click();
    });
  }
  if (importFile && importFile.addEventListener) {
    importFile.addEventListener("change", function () {
      const preset = importFile.getAttribute("data-import-text");
      if (typeof preset === "string") {
        applyImport(preset);
        return;
      }
      const file = importFile.files && importFile.files[0];
      const Reader = doc.defaultView && doc.defaultView.FileReader;
      if (!file || typeof Reader !== "function") {
        applyImport("");
        return;
      }
      const reader = new Reader();
      reader.onload = function () {
        applyImport(String(reader.result || ""));
      };
      reader.onerror = function () {
        applyImport("");
      };
      if (reader.readAsText) {
        reader.readAsText(file);
      }
    });
  }
  if (clearButton) {
    clearButton.addEventListener("click", function () {
      tag = "all";
      query = "";
      favoritesOnly = false;
      if (search) {
        search.value = "";
      }
      render();
    });
  }
  if (toggle) {
    toggle.addEventListener("click", function () {
      const current = rootEl.getAttribute("data-theme") === "dark" ? "dark" : "light";
      applyTheme(nextTheme(current));
    });
  }
  if (cardSizeInput) {
    cardSizeInput.addEventListener("input", function () {
      cardSize = clampCardSize(cardSizeInput.value);
      try {
        doc.defaultView.localStorage.setItem(CARD_SIZE_KEY, String(cardSize));
      } catch (error) {
        /* 隐私模式可能拒绝写入，当前页面仍使用刚选的宽度。 */
      }
      render();
    });
  }
  if (densityToggle) {
    densityToggle.addEventListener("click", function () {
      density = nextDensity(density);
      try {
        doc.defaultView.localStorage.setItem(DENSITY_KEY, density);
      } catch (error) {
        /* 隐私模式可能拒绝写入，当前页面仍切换密度。 */
      }
      render();
    });
  }
  function pickSpotlight() {
    const view = doc.defaultView;
    const unit = view && typeof view.randomUnit === "function" ? view.randomUnit() : Math.random();
    const index = spotlightPick(shownNames.length, unit);
    if (index < 0) {
      spotlightName = "";
      spotlightEmpty = true;
      render();
      return "";
    }
    spotlightName = shownNames[index];
    spotlightEmpty = false;
    render();
    return spotlightName;
  }
  function applyShuffle() {
    if (!shownNames.length) {
      shuffleEmpty = true;
      render();
      return "";
    }
    const view = doc.defaultView;
    const unit = view && typeof view.randomUnit === "function" ? view.randomUnit() : Math.random();
    let seed = Math.floor((Number(unit) || 0) * 4294967295) >>> 0;
    if (!seed) {
      seed = 1;
    }
    shuffleSeed = seed;
    shuffleEmpty = false;
    try {
      doc.defaultView.localStorage.setItem(SHUFFLE_KEY, String(seed));
    } catch (error) {
      /* 隐私模式可能拒绝写入，当前页面仍打乱顺序。 */
    }
    render();
    return String(seed);
  }
  if (shuffleButton) {
    shuffleButton.addEventListener("click", function () {
      applyShuffle();
    });
  }
  if (hideArchivedButton) {
    hideArchivedButton.addEventListener("click", function () {
      hideArchived = !hideArchived;
      try {
        doc.defaultView.localStorage.setItem(HIDE_ARCHIVED_KEY, hideArchived ? "1" : "");
      } catch (error) {
        /* 隐私模式可能拒绝写入，当前页面仍切换归档显示。 */
      }
      render();
    });
  }
  if (spotlightButton) {
    spotlightButton.addEventListener("click", function () {
      pickSpotlight();
    });
  }
  if (printButton) {
    printButton.addEventListener("click", function () {
      printPage(doc.defaultView);
    });
  }
  if (langToggle) {
    langToggle.addEventListener("click", function () {
      applyLang(nextLang(lang));
    });
  }
  if (cards && cards.addEventListener) {
    cards.addEventListener("click", function (event) {
      const copied = copyTarget(event && event.target);
      if (copied) {
        publishCardLink(copied);
        return;
      }
      const name = favoriteTarget(event && event.target);
      if (name) {
        favorites = toggleFavorite(favorites, name);
        try {
          doc.defaultView.localStorage.setItem(FAVORITES_KEY, JSON.stringify(favorites));
        } catch (error) {
          /* 隐私模式可能拒绝写入，当前页面仍切换收藏。 */
        }
        render();
        return;
      }
      noteOpened(openTarget(event && event.target));
    });
  }
  if (recentList && recentList.addEventListener) {
    recentList.addEventListener("click", function (event) {
      noteOpened(openTarget(event && event.target));
    });
  }
  if (favToggle) {
    favToggle.addEventListener("click", function () {
      favoritesOnly = !favoritesOnly;
      render();
    });
  }
  if (sortToggle) {
    sortToggle.addEventListener("click", function () {
      sortMode = nextSort(sortMode);
      shuffleSeed = null;
      shuffleEmpty = false;
      try {
        doc.defaultView.localStorage.setItem(SORT_KEY, sortMode);
        doc.defaultView.localStorage.setItem(SHUFFLE_KEY, "");
      } catch (error) {
        /* 隐私模式可能拒绝写入，当前页面仍切换排序。 */
      }
      render();
    });
  }
  if (helpToggle) {
    helpToggle.addEventListener("click", function () {
      setHelpOpen(!helpOpen, helpToggle);
    });
  }
  if (helpClose) {
    helpClose.addEventListener("click", function () {
      setHelpOpen(false);
    });
  }
  if (helpBox) {
    helpBox.addEventListener("click", function (event) {
      if (event && event.target === helpBox) {
        setHelpOpen(false);
      }
    });
  }
  if (doc.addEventListener) {
    doc.addEventListener("keydown", onKey);
  }
  applyTheme(initialTheme());
  applyLang(initialLang());

  function initialLang() {
    try {
      const saved = doc.defaultView.localStorage.getItem("gallery-lang");
      if (saved === "en" || saved === "zh") {
        return saved;
      }
    } catch (error) {
      /* 读不到已保存的语言时，使用页面默认的中文。 */
    }
    return "zh";
  }

  function writeCardSize(size) {
    const chosen = clampCardSize(size);
    cardSize = chosen;
    rootEl.setAttribute("data-card-size", String(chosen));
    if (rootEl.style && typeof rootEl.style.setProperty === "function") {
      rootEl.style.setProperty("--card-min", chosen + "px");
    }
    if (cardSizeInput) {
      cardSizeInput.value = String(chosen);
      cardSizeInput.setAttribute("aria-valuenow", String(chosen));
    }
  }

  function initialCardSize() {
    try {
      const saved = doc.defaultView.localStorage.getItem(CARD_SIZE_KEY);
      if (saved !== null && saved !== "") {
        return clampCardSize(saved);
      }
    } catch (error) {
      /* 读不到已保存的宽度时，使用 260。 */
    }
    return CARD_SIZE_DEFAULT;
  }

  function initialDensity() {
    try {
      const saved = doc.defaultView.localStorage.getItem(DENSITY_KEY);
      if (saved === "compact" || saved === "comfortable") {
        return saved;
      }
    } catch (error) {
      /* 读不到已保存的密度时，使用舒适间距。 */
    }
    return "comfortable";
  }

  function initialHideArchived() {
    try {
      return doc.defaultView.localStorage.getItem(HIDE_ARCHIVED_KEY) === "1";
    } catch (error) {
      /* 读不到已保存的选择时，归档条目仍然显示。 */
    }
    return false;
  }

  function initialShuffle() {
    try {
      const saved = doc.defaultView.localStorage.getItem(SHUFFLE_KEY);
      const n = Number(saved);
      if (n > 0 && n === n) {
        return n >>> 0;
      }
    } catch (error) {
      /* 读不到已保存的打乱种子时，保持收录或名称顺序。 */
    }
    return null;
  }

  function initialSort() {
    try {
      const saved = doc.defaultView.localStorage.getItem(SORT_KEY);
      if (saved === "name" || saved === "catalog") {
        return saved;
      }
    } catch (error) {
      /* 读不到已保存的排序时，使用收录顺序。 */
    }
    return "catalog";
  }
}

if (typeof module === "object" && module.exports) {
  module.exports = { PROJECTS: PROJECTS, TAGS: TAGS, COPY: COPY, visible: visible, selectedTag: selectedTag, parseFilterHash: parseFilterHash, buildFilterHash: buildFilterHash, filtersActive: filtersActive, shareUrl: shareUrl, focusStep: focusStep, typingInField: typingInField, favoritesCount: favoritesCount, favoritesExport: favoritesExport, favoritesImport: favoritesImport, EXPORT_NAME: EXPORT_NAME, nextTheme: nextTheme, nextLang: nextLang, nextSort: nextSort, nextDensity: nextDensity, spotlightPick: spotlightPick, printPage: printPage, sortProjects: sortProjects, shuffleProjects: shuffleProjects, SORT_KEY: SORT_KEY, SHUFFLE_KEY: SHUFFLE_KEY, ARCHIVED: ARCHIVED, isArchived: isArchived, HIDE_ARCHIVED_KEY: HIDE_ARCHIVED_KEY, DENSITY_KEY: DENSITY_KEY, CARD_SIZE_KEY: CARD_SIZE_KEY, CARD_SIZE_MIN: CARD_SIZE_MIN, CARD_SIZE_MAX: CARD_SIZE_MAX, CARD_SIZE_DEFAULT: CARD_SIZE_DEFAULT, clampCardSize: clampCardSize, cardUrl: cardUrl, copyTarget: copyTarget, FAVORITES_KEY: FAVORITES_KEY, RECENT_KEY: RECENT_KEY, RECENT_LIMIT: RECENT_LIMIT, parseFavorites: parseFavorites, parseRecent: parseRecent, rememberRecent: rememberRecent, openTarget: openTarget, toggleFavorite: toggleFavorite, mount: mount };
}

if (typeof document !== "undefined") {
  document.addEventListener("DOMContentLoaded", function () {
    mount(document);
  });
}
