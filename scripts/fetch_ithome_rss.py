#!/usr/bin/env python3
"""
fetch_ithome_rss.py - 从 IT之家 RSS 获取最新新闻。
默认输出格式: 标题 + 内容（最多30条）
用法:
  python fetch_ithome_rss.py [--max N]
如果不指定 --max，默认返回30条条目。
输出纯文本到标准输出。
"""

import sys
import ssl
import urllib.request
import xml.etree.ElementTree as ET
import re

# 禁用 SSL 验证（如需要）
try:
    ssl._create_default_https_context = ssl._create_unverified_https_context
except AttributeError:
    pass

def fetch_rss(url="https://www.ithome.com/rss/"):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                      "AppleWebKit/537.36 (KHTML, like Gecko) "
                      "Chrome/67.0.3396.99 Safari/537.36"
    }
    request = urllib.request.Request(url=url, headers=headers)
    content = urllib.request.urlopen(request, timeout=10).read()
    return content

def parse_rss(xml_content, max_items=30):
    # 解析 XML
    root = ET.fromstring(xml_content)

    # RSS 2.0 格式: <rss><channel><item>...
    items = root.findall('.//item')
    if not items:
        # 尝试 Atom 格式: <feed><entry>...
        items = root.findall('.//entry')

    lines = []
    count = 0
    for item in items:
        if count >= max_items:
            break

        # 标题
        title_elem = item.find('title')
        title = title_elem.text.strip() if title_elem is not None else "无标题"

        # 内容/描述 - 尝试多个字段
        content_text = ""
        for tag in ['description', 'summary', 'content']:
            content_elem = item.find(tag)
            if content_elem is not None:
                raw = content_elem.text or ""
                if raw.strip():
                    # 去除 HTML 标签，保留纯文本
                    text = re.sub(r'<[^>]*>', '', raw).strip()
                    # 合并空白字符为单空格
                    text = ' '.join(text.split())
                    content_text = text
                    break

        # 构建输出: N. 标题 + 内容 (如有)
        if content_text:
            lines.append((title, content_text))
        else:
            lines.append((title, ""))
        count += 1

    # 输出格式: 序号. 标题 + 空行 + 内容(如有)，条目之间空两行
    output_lines = []
    for i, (title, content) in enumerate(lines):
        output_lines.append(f"{i+1}. {title}")
        if content:
            output_lines.append("")
            output_lines.append(content)
        # 如果不是最后一条，加两个空行
        if i < len(lines) - 1:
            output_lines.append("")
            output_lines.append("")

    return "\n".join(output_lines).strip()

def main():
    max_items = 30
    args = sys.argv[1:]
    for a in args:
        if a.startswith('--max='):
            try:
                max_items = int(a.split('=',1)[1])
            except:
                pass
    try:
        xml_content = fetch_rss()
        result = parse_rss(xml_content, max_items)
        print(result)
    except Exception as e:
        print(f"抓取失败: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()