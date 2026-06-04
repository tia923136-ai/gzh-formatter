# 公众号排版工具

> Markdown 写文章 → 一键排版成微信 HTML → 自动配封面 → 直发草稿箱。
> 一个人、一条命令、10 秒搞定。

## 5 分钟上手

### 1. 安装

```bash
# Python 3.9+ 即可，无需额外依赖
git clone https://github.com/tia923136-ai/gzh-formatter.git
cd gzh-formatter
```

### 2. 配置

```bash
cp .env.example .env
```

编辑 `.env`，填入你的：
- `WECHAT_APP_ID` / `WECHAT_APP_SECRET`（公众号后台获取）
- `UNSPLASH_ACCESS_KEY`（[免费注册](https://unsplash.com/developers)）

### 3. 改品牌样式

打开 `style_template.py`，替换所有 `🔧 改成你的` 标记处：
- 品牌色、字体
- 头图/尾图 URL
- 作者信息
- 往期推荐链接

### 4. 开始使用

```bash
# 排版 + 封面 + 发布到微信草稿箱
python publish.py article.md

# 仅生成 HTML 预览
python publish.py article.md --html-only
```

## Markdown 写作格式

支持标准 Markdown 语法：

```markdown
# 文章标题（只在 HTML 里跳过，用文件名或 --title 传标题）

## 第一章（自动编号 01、02...）
正文段落。

### 小标题

- 列表项
- 列表项

> 引用块

**粗体** *斜体* `代码` [链接](url)

| 表头1 | 表头2 |
|-------|-------|
| 数据  | 数据  |
```

## 文件结构

```
gzh-formatter/
├── publish.py          # 一键入口
├── formatter.py        # Markdown → 微信 HTML（不需要改）
├── style_template.py   # ★ 品牌样式（改成你自己的）
├── cover.py            # 封面图（Unsplash）
├── wechat_api.py       # 微信 API（不需要改）
├── .env.example        # 环境变量模板
└── README.md
```

## 常见问题

**Q: 头图/尾图怎么获取微信 CDN URL？**
A: 先用 `--html-only` 生成本地 HTML，手动上传图片到公众号素材库，从素材库获取 URL 后填到 `style_template.py` 的 `IMAGES` 里。

**Q: 可以不用 Unsplash 封面吗？**
A: 可以。用 `--html-only` 生成 HTML，手动在公众号后台选封面。

**Q: 需要什么 Python 版本？**
A: Python 3.9+，零第三方依赖（只用标准库 urllib/json/re/os）。
