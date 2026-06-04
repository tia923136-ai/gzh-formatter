# -*- coding: utf-8 -*-
"""
微信公众号排版核心 — Markdown → 微信 HTML

用法:
    from formatter import WeChatFormatter
    f = WeChatFormatter()
    html = f.format(markdown_text)

样式配置: style_template.py（改成你的品牌即可，无需改本文件）
"""

import re
from style_template import COLORS, FONTS, IMAGES, LAYOUT, FOOTER_CONFIG


class WeChatFormatter:
    def __init__(self):
        self.colors = COLORS
        self.fonts = FONTS
        self.images = IMAGES
        self.layout = LAYOUT
        self.footer_config = FOOTER_CONFIG
        self._h2_counter = 0

    def format(self, markdown: str) -> str:
        self._h2_counter = 0
        html = self._md_to_html(markdown)
        html = self._apply_styles(html)
        return self._wrap(html)

    def _md_to_html(self, text: str) -> str:
        lines = text.split('\n')
        out = []
        in_ul = in_ol = in_quote = in_table = False
        quote_buf = []
        table_buf = []

        for line in lines:
            s = line.strip()

            if s.startswith('> '):
                if not in_quote:
                    in_quote = True
                    quote_buf = []
                quote_buf.append(s[2:])
                continue
            elif in_quote:
                out.append(f'<blockquote>{"<br>".join(quote_buf)}</blockquote>')
                in_quote = False

            if s.startswith('|') and s.endswith('|'):
                if not in_table:
                    in_table = True
                    table_buf = []
                table_buf.append(s)
                continue
            elif in_table:
                out.append(self._parse_table(table_buf))
                in_table = False

            if s.startswith('- ') or s.startswith('* '):
                if in_ol: out.append('</ol>'); in_ol = False
                if not in_ul: out.append('<ul>'); in_ul = True
                out.append(f'<li>{self._fmt(s[2:])}</li>')
                continue

            m = re.match(r'^(\d+)\.\s+(.+)$', s)
            if m:
                if in_ul: out.append('</ul>'); in_ul = False
                if not in_ol: out.append('<ol>'); in_ol = True
                out.append(f'<li>{self._fmt(m.group(2))}</li>')
                continue

            if in_ul: out.append('</ul>'); in_ul = False
            if in_ol: out.append('</ol>'); in_ol = False

            if s.startswith('### '): out.append(f'<h3>{self._fmt(s[4:])}</h3>')
            elif s.startswith('## '): out.append(f'<h2>{self._fmt(s[3:])}</h2>')
            elif s.startswith('# '): pass
            elif s in ['---', '***', '___']: out.append('<hr>')
            elif re.match(r'^!\[([^\]]*)\]\(([^)]+)\)$', s):
                m = re.match(r'^!\[([^\]]*)\]\(([^)]+)\)$', s)
                out.append(f'<img src="{m.group(2)}" alt="{m.group(1)}" />')
            elif s: out.append(f'<p>{self._fmt(s)}</p>')

        if in_quote: out.append(f'<blockquote>{"<br>".join(quote_buf)}</blockquote>')
        if in_table: out.append(self._parse_table(table_buf))
        if in_ul: out.append('</ul>')
        if in_ol: out.append('</ol>')
        return '\n'.join(out)

    def _parse_table(self, rows: list) -> str:
        def split_cells(row):
            return [c.strip() for c in row.strip('|').split('|')]

        if len(rows) < 2:
            return ''.join(f'<p>{self._fmt(r)}</p>' for r in rows)

        headers = split_cells(rows[0])
        sep_line = rows[1].strip('|').replace('|', '').replace('-', '').replace(':', '').strip()
        has_header = len(sep_line) == 0
        data_start = 2 if has_header else 1

        html = '<table>'
        if has_header:
            html += '<thead><tr>'
            for h in headers:
                html += f'<th>{self._fmt(h)}</th>'
            html += '</tr></thead>'

        html += '<tbody>'
        data_rows = rows[data_start:] if has_header else rows
        for row in data_rows:
            cells = split_cells(row)
            html += '<tr>'
            for cell in cells:
                html += f'<td>{self._fmt(cell)}</td>'
            html += '</tr>'
        html += '</tbody></table>'
        return html

    def _fmt(self, t: str) -> str:
        t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
        t = re.sub(r'(?<!\*)\*([^*]+?)\*(?!\*)', r'<em>\1</em>', t)
        t = re.sub(r'`([^`]+?)`', r'<code>\1</code>', t)
        t = re.sub(r'\[([^\]]+?)\]\(([^)]+?)\)', r'<a href="\2">\1</a>', t)
        t = re.sub(r'==(.+?)==', r'<mark>\1</mark>', t)
        return t

    def _apply_styles(self, html: str) -> str:
        c = self.colors
        f = self.fonts
        l = self.layout

        def _h2_replace(m):
            self._h2_counter += 1
            num = f'{self._h2_counter:02d}'
            title = m.group(1)
            ct = l['h2_cap_tag']
            ht = l['h2_title']
            return (
                f'<section style="display:{l["h2"]["display"]};align-items:{l["h2"]["align_items"]};'
                f'gap:{l["h2"]["gap"]};margin:{l["h2"]["margin"]};">'
                f'<span style="background:{ct["background"]};color:{ct["color"]};'
                f'font-family:{ct["font_family"]};font-size:{ct["font_size"]};'
                f'font-weight:{ct["font_weight"]};padding:{ct["padding"]};'
                f'border-radius:{ct["border_radius"]};letter-spacing:{ct["letter_spacing"]};">'
                f'{num}</span>'
                f'<h2 style="font-size:{ht["font_size"]};font-weight:{ht["font_weight"]};'
                f'color:{ht["color"]};margin:{ht["margin"]};line-height:{ht["line_height"]};">'
                f'{title}</h2></section>'
            )
        html = re.sub(r'<h2>(.*?)</h2>', _h2_replace, html)

        def _h3_replace(m):
            title = m.group(1)
            h = l['h3']
            return (
                f'<h3 style="font-size:{h["font_size"]};font-weight:{h["font_weight"]};'
                f'color:{h["color"]};margin:{h["margin"]};">{title}</h3>'
            )
        html = re.sub(r'<h3>(.*?)</h3>', _h3_replace, html)

        for old, new in {
            '<p>': f'<p style="font-size:{l["paragraph"]["font_size"]};font-weight:{l["paragraph"]["font_weight"]};color:{c["primary"]};line-height:{l["paragraph"]["line_height"]};margin:{l["paragraph"]["margin"]};letter-spacing:{l["paragraph"]["letter_spacing"]};text-align:{l["paragraph"]["text_align"]};clear:both;min-height:1em;">',
            '<blockquote>': f'<blockquote style="border-left:{l["blockquote"]["border_left"]};padding:{l["blockquote"]["padding"]};margin:{l["blockquote"]["margin"]};background:{l["blockquote"]["background"]};color:{l["blockquote"]["color"]};font-size:{l["blockquote"]["font_size"]};font-weight:{l["blockquote"]["font_weight"]};line-height:{l["blockquote"]["line_height"]};letter-spacing:{l["blockquote"]["letter_spacing"]};">',
            '<strong>': f'<strong style="color:{l["strong"]["color"]};font-weight:{l["strong"]["font_weight"]};">',
            '<mark>': f'<mark style="background:linear-gradient(transparent 60%,{c["highlight_bg"]} 60%);padding:0 2px;">',
            '<em>': f'<em style="font-style:{l["em"]["font_style"]};">',
            '<ul>': f'<section style="margin:14px 0 18px;">',
            '</ul>': '</section>',
            '<ol>': f'<section style="margin:14px 0 18px;">',
            '</ol>': '</section>',
            '<a href=': f'<a style="color:{l["a"]["color"]};text-decoration:{l["a"]["text_decoration"]};" href=',
            '<code>': f'<code style="font-family:{l["code"]["font_family"]};font-size:{l["code"]["font_size"]};background:{l["code"]["background"]};padding:{l["code"]["padding"]};color:{l["code"]["color"]};border:{l["code"]["border"]};">',
            '<hr>': f'<hr style="border:{l["hr"]["border"]};height:{l["hr"]["height"]};background:{l["hr"]["background"]};margin:{l["hr"]["margin"]};">',
            '<table>': f'<table style="width:{l["table"]["width"]};border-collapse:{l["table"]["border_collapse"]};margin:{l["table"]["margin"]};font-size:{l["table"]["font_size"]};">',
            '<th>': f'<th style="background:{l["th"]["background"]};color:{l["th"]["color"]};font-weight:{l["th"]["font_weight"]};padding:{l["th"]["padding"]};text-align:{l["th"]["text_align"]};font-size:{l["th"]["font_size"]};word-break:{l["th"]["word_break"]};overflow-wrap:{l["th"]["overflow_wrap"]};">',
            '<td>': f'<td style="padding:{l["td"]["padding"]};border-bottom:{l["td"]["border_bottom"]};color:{l["td"]["color"]};font-size:{l["td"]["font_size"]};word-break:{l["td"]["word_break"]};overflow-wrap:{l["td"]["overflow_wrap"]};">',
            '<img src=': '<img style="width:100%;display:block;border-radius:8px;margin:16px auto;" src=',
        }.items():
            html = html.replace(old, new)

        def _li_replace(m):
            content = m.group(1)
            return (
                f'<p style="font-size:{f["size"]};color:{c["primary"]};'
                f'font-weight:{l["list_item"]["font_weight"]};'
                f'line-height:{l["list_item"]["line_height"]};'
                f'margin:{l["list_item"]["margin"]};letter-spacing:{l["list_item"]["letter_spacing"]};padding-left:18px;'
                f'text-indent:-18px;text-align:left;clear:both;min-height:1em;">'
                f'<span style="color:{c["accent"]};margin-right:8px;font-size:8px;vertical-align:middle;">●</span>'
                f'{content}</p>'
            )
        html = re.sub(r'<li>(.*?)</li>', _li_replace, html, flags=re.DOTALL)

        return html

    def _wrap(self, html: str) -> str:
        f = self.fonts
        c = self.colors
        l = self.layout

        outer_style = f'max-width:{l["outer"]["max_width"]};margin:0 auto;font-family:{f["family"]};font-size:{f["size"]};line-height:{l["outer"]["line_height"]};letter-spacing:{l["outer"]["letter_spacing"]};color:{c["primary"]};padding:32px 0;background:#fff;text-align:left;'

        full_html = f'<section style="{outer_style}">\n'
        full_html += self.header_section()
        full_html += '<section style="padding:0 16px;">\n'
        full_html += html + '\n'
        full_html += '</section>\n'
        full_html += self.footer_section()
        full_html += '</section>'
        return full_html

    def header_section(self) -> str:
        header_url = self.images.get('header', '')
        if not header_url:
            return ''

        return f'''<section style="margin:-32px 0 20px;padding:0;">
  <img src="{header_url}" style="width:100%;display:block;" />
</section>
'''

    def footer_section(self) -> str:
        footer_url = self.images.get('footer', '')
        past_articles = [
            {**a, "title": a["title"].replace("📖 ", "", 1).strip()}
            for a in self.footer_config.get("past_articles", [])
        ]

        footer_img = ''
        if footer_url:
            footer_img = f'''<section style="margin:20px 0 0;padding:0;">
  <img src="{footer_url}" style="width:100%;display:block;" />
</section>
'''

        links_html = ''
        for article in past_articles:
            links_html += (
                f'<p style="margin:12px 0;line-height:1.5;">'
                f'<a href="{article["url"]}" style="color:#5D6B89;font-size:14px;font-weight:500;line-height:1.5;text-decoration:none;">'
                f'{article["title"]}</a></p>\n'
            )

        return f'''
{footer_img}<section style="text-align:center;margin:40px 0 16px;padding:0 16px;">
  <p style="font-size:13px;color:#6B7280;margin:0 0 16px;font-weight:500;line-height:1.5;letter-spacing:0;">往期推荐</p>
  {links_html}</section>
'''
