# -*- coding: utf-8 -*-
"""
公众号排版工具 — 一键入口

用法:
    python publish.py article.md              # 排版+封面 → 微信草稿箱
    python publish.py article.md --html-only  # 仅生成 HTML，不发布

依赖: .env 文件（复制 .env.example 填写你的密钥）
"""

import sys
import os
import argparse

from formatter import WeChatFormatter
from cover import CoverGenerator
from wechat_api import get_token, upload_cover, add_draft


def main():
    parser = argparse.ArgumentParser(description="公众号排版工具 — Markdown → 微信草稿箱")
    parser.add_argument("markdown_file", help="Markdown 文章文件路径")
    parser.add_argument("--html-only", action="store_true", help="仅生成 HTML，不发布到微信")
    parser.add_argument("--title", help="文章标题（默认取文件名）")
    parser.add_argument("--author", help="作者名（默认取 style_template.py 配置）")
    args = parser.parse_args()

    # 1. 读取 Markdown
    if not os.path.exists(args.markdown_file):
        print(f"❌ 文件不存在: {args.markdown_file}")
        sys.exit(1)

    with open(args.markdown_file, "r", encoding="utf-8") as f:
        markdown = f.read()

    # 2. 提取标题
    title = args.title
    if not title:
        # 尝试从 Markdown 第一行取 #
        first_line = markdown.strip().split("\n")[0]
        if first_line.startswith("# "):
            title = first_line[2:].strip()
        else:
            title = os.path.splitext(os.path.basename(args.markdown_file))[0]

    print(f"📝 文章标题: {title}")

    # 3. 格式化
    print("🎨 排版中...")
    formatter = WeChatFormatter()
    html = formatter.format(markdown)

    # 保存 HTML
    html_file = args.markdown_file.replace(".md", ".html")
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"✅ HTML 已生成: {html_file}")

    if args.html_only:
        print("✅ 完成（仅HTML模式）")
        return

    # 4. 生成封面
    print("🖼️  生成封面...")
    try:
        cover_gen = CoverGenerator()
        cover_result = cover_gen.generate(title)
        print(f"✅ 封面: {cover_result.get('photographer', '')}")
    except Exception as e:
        print(f"⚠️  封面生成失败: {e}")
        print("   请手动上传封面图")
        return

    # 5. 上传封面到微信
    print("📤 上传封面...")
    try:
        token = get_token()
        cover_bytes = cover_result["image_bytes"]
        success, media_id = upload_cover(token, cover_bytes, "cover.jpg")
        if not success:
            print(f"❌ 封面上传失败: {media_id}")
            return
        thumb_media_id = media_id
    except Exception as e:
        print(f"❌ 封面上传失败: {e}")
        return

    # 6. 发布到微信草稿箱
    print("📮 发布到微信草稿箱...")
    try:
        success, result = add_draft(
            token,
            title=title,
            content=html,
            thumb_media_id=thumb_media_id,
            author=args.author,
        )
        if success:
            print(f"✅ 已发布到微信草稿箱！media_id: {result}")
        else:
            print(f"❌ 发布失败: {result}")
    except Exception as e:
        print(f"❌ 发布失败: {e}")


if __name__ == "__main__":
    main()
