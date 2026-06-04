# -*- coding: utf-8 -*-
"""
微信公众号 API 封装

功能：获取 token、上传图片、上传封面、添加草稿。
仅依赖 Python 标准库（urllib）。
"""

import os
import json
import time
import urllib.request
import urllib.error

BASE_URL = "https://api.weixin.qq.com/cgi-bin"

_token_cache = {"token": None, "expires": 0}


def get_token(app_id=None, app_secret=None):
    """获取 access_token（带缓存，7200秒有效）"""
    app_id = app_id or os.environ.get("WECHAT_APP_ID", "")
    app_secret = app_secret or os.environ.get("WECHAT_APP_SECRET", "")

    if not app_id or not app_secret:
        raise ValueError("缺少 WECHAT_APP_ID 或 WECHAT_APP_SECRET，请在 .env 中配置")

    if _token_cache["token"] and time.time() < _token_cache["expires"]:
        return _token_cache["token"]

    url = f"{BASE_URL}/token?grant_type=client_credential&appid={app_id}&secret={app_secret}"
    resp = urllib.request.urlopen(url, timeout=10)
    data = json.loads(resp.read().decode("utf-8"))

    if "access_token" not in data:
        raise Exception(f"获取 token 失败: {data.get('errmsg', data)}")

    _token_cache["token"] = data["access_token"]
    _token_cache["expires"] = time.time() + data.get("expires_in", 7200) - 300
    print(f"[WeChatAPI] Token 获取成功")
    return _token_cache["token"]


def upload_cover(token, image_bytes, filename="cover.jpg"):
    """
    上传永久封面素材 → 返回 media_id

    使用 material/add_material 接口。
    """
    url = f"{BASE_URL}/material/add_material?access_token={token}&type=image"
    boundary = "----WeChatFormBoundary7MA4YWxkTrZu0gW"

    body = (
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="media"; filename="{filename}"\r\n'
        f"Content-Type: image/jpeg\r\n\r\n"
    ).encode("utf-8") + image_bytes + f"\r\n--{boundary}--\r\n".encode("utf-8")

    req = urllib.request.Request(
        url, data=body,
        headers={"Content-Type": f"multipart/form-data; boundary={boundary}"},
    )
    resp = urllib.request.urlopen(req, timeout=30)
    result = json.loads(resp.read().decode("utf-8"))

    if "media_id" in result:
        print(f"[WeChatAPI] 封面上传成功: {result['media_id']}")
        return True, result["media_id"]
    else:
        error = f"({result.get('errcode', 0)}) {result.get('errmsg', '失败')}"
        print(f"[WeChatAPI] 封面上传失败: {error}")
        return False, error


def add_draft(token, title, content, thumb_media_id, author="", digest="", need_open_comment=0):
    """
    添加文章到微信草稿箱

    Args:
        token: access_token
        title: 文章标题
        content: 微信HTML内容
        thumb_media_id: 封面 media_id
        author: 作者名（可选）
        digest: 摘要（可选）
        need_open_comment: 是否开启留言（0/1）

    Returns:
        (success: bool, media_id_or_error: str)
    """
    url = f"{BASE_URL}/draft/add?access_token={token}"

    articles = [{
        "title": title,
        "content": content,
        "content_source_url": "",
        "thumb_media_id": thumb_media_id,
        "author": author,
        "digest": digest,
        "need_open_comment": need_open_comment,
        "only_fans_can_comment": 0,
    }]

    body = json.dumps({"articles": articles}, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json"})
    resp = urllib.request.urlopen(req, timeout=30)
    result = json.loads(resp.read().decode("utf-8"))

    if "media_id" in result:
        print(f"[WeChatAPI] 草稿添加成功: {result['media_id']}")
        return True, result["media_id"]
    else:
        error = f"({result.get('errcode', 0)}) {result.get('errmsg', '失败')}"
        print(f"[WeChatAPI] 草稿添加失败: {error}")
        return False, error
