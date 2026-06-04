# -*- coding: utf-8 -*-
"""
🌟 品牌样式模板 — 改成你自己的品牌即可！

所有「🔧 改成你的」标记处都需要替换为你的品牌信息。
改完保存，formatter.py 会自动读取。

===== 快速配置清单 =====
1. COLORS       → 品牌色
2. FONTS        → 正文字体/大小
3. IMAGES       → 头图/尾图 URL
4. AUTHOR       → 你的作者信息
5. FOOTER_CONFIG → 往期推荐链接
"""

# ═══════════════════════════════════════════════
# 🔧 改成你的 — 品牌色
# ═══════════════════════════════════════════════
COLORS = {
    'primary': '#181A1E',              # 🔧 正文色
    'title': '#181A1E',                # 🔧 主标题色
    'section': '#F09A1A',              # 🔧 H2编号文字色（品牌强调色）
    'section_bg': '#181A1E',           # 🔧 H2编号背景色
    'accent': '#F09A1A',               # 🔧 品牌强调色（列表圆点、链接hover等）
    'quote': '#181A1E',                # 🔧 引用文字色
    'quote_border': '#F09A1A',         # 🔧 引用左边框色
    'quote_bg': '#FFF8F0',             # 🔧 引用背景色
    'link': '#576b95',                 # 🔧 链接色（微信默认蓝 #576b95）
    'code_bg': '#F3F4F6',              # 🔧 代码背景
    'code_border': '#E5E7EB',          # 🔧 代码边框
    'code_accent': '#D97706',          # 🔧 代码高亮色
    'separator': 'rgba(240,154,26,0.35)',  # 🔧 分割线色
    'highlight_bg': 'rgba(240,154,26,0.18)',  # 🔧 高亮底色
}

# ═══════════════════════════════════════════════
# 🔧 改成你的 — 字体
# ═══════════════════════════════════════════════
FONTS = {
    'family': "'PingFang SC', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', 'Microsoft YaHei', sans-serif",
    'size': '15px',          # 🔧 正文字号
    'line_height': '1.68',   # 🔧 正文行高
    'letter_spacing': '0',   # 🔧 字间距
    'h2_size': '21px',       # 🔧 H2 标题字号
    'h3_size': '17px',       # 🔧 H3 子标题字号
    'small': '15px',
    'tiny': '13px',
    'code': "'SF Mono', 'Fira Code', Consolas, monospace",
    'cap_tag': "'Montserrat', sans-serif",  # 🔧 H2编号标签字体（英文）
}

# ═══════════════════════════════════════════════
# 🔧 改成你的 — 头图和尾图
# 
# 获取微信CDN URL的方法：
# 1. 在公众号后台手动上传图片到素材库
# 2. 通过「素材管理」获取 URL，或
# 3. 先用本工具发布一次，图片会自动上传到微信CDN
# ═══════════════════════════════════════════════
IMAGES = {
    # 🔧 改成你的公众号头图URL（微信CDN格式: http://mmbiz.qpic.cn/...）
    'header': '',
    # 🔧 改成你的公众号尾图URL
    'footer': '',
}

# ═══════════════════════════════════════════════
# 🔧 改成你的 — 作者信息
# ═══════════════════════════════════════════════
AUTHOR = {
    'name': '你的名字',           # 🔧
    'tag': '你的标签',            # 🔧 如「AI创业者」
    'desc': '你的简介',           # 🔧 如「前投资人 | 一人公司」
    'wechat': '你的微信号',       # 🔧
}

# ═══════════════════════════════════════════════
# 🔧 改成你的 — 底部配置
# ═══════════════════════════════════════════════
FOOTER_CONFIG = {
    'template_path': None,
    'wechat_profile': {
        'nickname': '你的公众号名称',          # 🔧
        'alias': '你的公众号简介',             # 🔧
    },
    # 🔧 改成你自己的往期文章（至少3篇）
    'past_articles': [
        {
            'title': '你的往期文章标题1',
            'url': 'https://mp.weixin.qq.com/s/你的文章ID'
        },
        {
            'title': '你的往期文章标题2',
            'url': 'https://mp.weixin.qq.com/s/你的文章ID'
        },
        {
            'title': '你的往期文章标题3',
            'url': 'https://mp.weixin.qq.com/s/你的文章ID'
        },
    ],
}

# ═══════════════════════════════════════════════
# 布局样式（一般不需要改，除非你想调间距）
# ═══════════════════════════════════════════════
LAYOUT = {
    'outer': {
        'max_width': '680px',
        'padding': '32px 16px 32px',
        'line_height': '1.68',
        'letter_spacing': '0',
    },
    'h2': {
        'display': 'flex',
        'align_items': 'center',
        'gap': '12px',
        'margin': '26px 0 10px',
    },
    'h2_cap_tag': {
        'background': '#181A1E',
        'color': '#F09A1A',
        'font_family': "'Montserrat', sans-serif",
        'font_size': '13px',
        'font_weight': '800',
        'padding': '4px 12px',
        'border_radius': '3px',
        'letter_spacing': '1px',
    },
    'h2_title': {
        'font_size': '21px',
        'font_weight': '600',
        'color': '#181A1E',
        'margin': '0',
        'line_height': '1.3',
    },
    'h3': {
        'font_size': '17px',
        'font_weight': '600',
        'color': '#181A1E',
        'margin': '22px 0 8px',
        'padding_left': '22px',
        'position': 'relative',
    },
    'paragraph': {
        'margin': '0 0 12px',
        'padding': '0',
        'line_height': '1.68',
        'text_align': 'left',
        'font_size': '15px',
        'font_weight': '300',
        'letter_spacing': '0',
    },
    'blockquote': {
        'border_left': '3px solid #F09A1A',
        'padding': '16px 18px',
        'margin': '24px 0',
        'background': '#FFF8F0',
        'font_size': '15px',
        'font_weight': '300',
        'color': '#181A1E',
        'line_height': '1.68',
        'letter_spacing': '0',
    },
    'hr': {
        'border': 'none',
        'height': '1px',
        'background': 'linear-gradient(90deg, transparent 10%, rgba(240,154,26,0.35) 50%, transparent 90%)',
        'margin': '28px 0',
    },
    'list_item': {
        'margin': '8px 0',
        'padding': '0',
        'line_height': '1.68',
        'font_weight': '300',
        'letter_spacing': '0',
    },
    'list_content': {
        'font_size': '15px',
        'color': '#181A1E',
        'line_height': '1.68',
        'margin': '5px 0 15px 20px',
        'text_align': 'left',
    },
    'conclusion': {
        'font_size': '15px',
        'color': '#181A1E',
        'line_height': '1.68',
        'margin': '25px 0 15px 0',
        'text_align': 'left',
    },
    'cta': {
        'font_size': '15px',
        'color': '#181A1E',
        'line_height': '1.68',
        'margin': '15px 0',
        'text_align': 'left',
    },
    'strong': {
        'color': 'inherit',
        'font_weight': '600',
    },
    'em': {
        'font_style': 'italic',
    },
    'code': {
        'background': '#F3F4F6',
        'padding': '3px 8px',
        'border': '1px solid #E5E7EB',
        'font_family': "'SF Mono', 'Fira Code', Consolas, monospace",
        'font_size': '13px',
        'color': '#D97706',
    },
    'a': {
        'color': '#576b95',
        'text_decoration': 'none',
    },
    'table': {
        'width': '100%',
        'border_collapse': 'collapse',
        'margin': '20px 0',
        'font_size': '13px',
    },
    'th': {
        'background': '#181A1E',
        'color': '#FFFFFF',
        'font_weight': '700',
        'padding': '8px 10px',
        'text_align': 'left',
        'font_size': '13px',
        'word_break': 'break-all',
        'overflow_wrap': 'break-word',
    },
    'td': {
        'padding': '8px 10px',
        'border_bottom': '1px solid #E5E7EB',
        'color': '#181A1E',
        'font_size': '13px',
        'word_break': 'break-all',
        'overflow_wrap': 'break-word',
    },
}
