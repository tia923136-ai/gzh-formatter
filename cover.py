# -*- coding: utf-8 -*-
"""
封面图生成 — 使用 Unsplash API 自动匹配关键词

微信公众号封面尺寸：900x383 (2.35:1)
需要环境变量: UNSPLASH_ACCESS_KEY（免费注册: https://unsplash.com/developers）
"""

import os
import json
import urllib.request
import urllib.parse
import urllib.error
from typing import Dict, List, Optional


class CoverGenerator:
    UNSPLASH_API_URL = "https://api.unsplash.com"
    COVER_SIZE = (900, 383)

    KEYWORD_MAPPING = {
        "AI": "artificial intelligence",
        "人工智能": "artificial intelligence",
        "创业": "startup entrepreneurship",
        "副业": "side hustle business",
        "一人公司": "solo entrepreneur",
        "工具": "digital tools technology",
        "效率": "productivity workspace",
        "赚钱": "business success",
        "变现": "monetization business",
        "知识付费": "online education learning",
        "自媒体": "content creator",
        "公众号": "social media marketing",
        "写作": "writing creative",
        "投资": "investment finance",
        "商业": "business corporate",
        "未来": "future technology",
        "趋势": "trends innovation",
    }

    def __init__(self, access_key: Optional[str] = None):
        self.access_key = access_key or os.environ.get("UNSPLASH_ACCESS_KEY", "")
        if not self.access_key:
            raise ValueError("缺少 UNSPLASH_ACCESS_KEY 环境变量")

    def generate(self, title: str, keywords: List[str] = None) -> Dict:
        """
        根据标题生成封面图

        Returns:
            {
                "image_bytes": bytes,
                "photographer": str,
                "photographer_url": str,
                "image_url": str,
            }
        """
        query = self._extract_query(title, keywords)
        image_data = self._search_and_download(query)

        print(f"[Cover] 封面生成成功 | 关键词: {query} | 摄影师: {image_data['photographer']}")
        return image_data

    def _extract_query(self, title: str, keywords: List[str] = None) -> str:
        if keywords:
            return " ".join(keywords[:3])

        for cn, en in self.KEYWORD_MAPPING.items():
            if cn in title:
                return en

        return "technology business"

    def _search_and_download(self, query: str) -> Dict:
        params = urllib.parse.urlencode({
            "query": query,
            "orientation": "landscape",
            "per_page": "5",
        })
        url = f"{self.UNSPLASH_API_URL}/search/photos?{params}"

        req = urllib.request.Request(url, headers={
            "Authorization": f"Client-ID {self.access_key}",
            "Accept-Version": "v1",
        })

        try:
            resp = urllib.request.urlopen(req, timeout=15)
            data = json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8") if e.fp else ""
            raise Exception(f"Unsplash API 错误 ({e.code}): {body[:200]}")
        except Exception as e:
            raise Exception(f"Unsplash 请求失败: {e}")

        results = data.get("results", [])
        if not results:
            raise Exception(f"未找到封面图片，关键词: {query}")

        photo = results[0]
        raw_url = photo["urls"]["raw"]
        image_url = f"{raw_url}&w=900&h=383&fit=crop&crop=entropy"

        img_req = urllib.request.Request(image_url)
        img_resp = urllib.request.urlopen(img_req, timeout=20)
        image_bytes = img_resp.read()

        return {
            "image_bytes": image_bytes,
            "photographer": photo["user"]["name"],
            "photographer_url": f"{photo['user']['links']['html']}?utm_source=公众号排版工具",
            "image_url": image_url,
        }
