---
name: ithome-news
skillId: ithome-news
basesDir: skills/ithome-news
description: 从 IT 之家 RSS 获取最新科技新闻。
---

# ithome-news 技能

从 IT 之家 (ithome.com) RSS 源获取最新科技新闻。

## 触发

用户说："看看每日新闻"、"读每日新闻"、"今日新闻" 等。

## 工作流程

1. **执行脚本**  
   运行：
   ```bash
   python {baseDir}/scripts/fetch_ithome_rss.py [--max N]
   ```
   默认返回 30 条新闻。

2. **抓取并返回**  
   从 `https://www.ithome.com/rss/` 抓取 RSS，解析并格式化输出。

## 输出格式

```
N. 标题

内容（如果有）
```

条目之间空两行分隔。

## 脚本参数

- `--max N`：返回的最大条目数（默认 30）

## 注意事项

- 需要网络连接访问 ithome.com RSS
- 使用 urllib 和 BeautifulSoup 解析
- 如遇到 SSL 错误会被自动处理
- 脚本会直接输出结果，无需额外处理
