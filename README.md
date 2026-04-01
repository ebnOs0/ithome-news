# ithome-news - OpenClaw IT 之家新闻技能

[![OpenClaw](https://img.shields.io/badge/Powered_by-OpenClaw-6366f1)](https://openclaw.ai)
[![License: MIT](https://img.shields.io/badge/License-MIT-10b981)](LICENSE)

一个简洁高效的 OpenClaw 技能，从 IT 之家 (ITHOME.com) RSS 源获取最新科技新闻并自动推送。

## 🎯 特点

- 📰 实时抓取 IT 之家科技新闻 RSS
- 🤖 完全自动化，支持 cron 定时推送
- 📱 适配 OpenClaw 消息格式，开箱即用
- ⚙️ 简单配置，易于定制
- 📖 详细的文档和示例

## 📦 安装

### 快速开始

```bash
# 1. 克隆到 skills 目录
cd ~/.openclaw/workspace/skills
git clone https://github.com/ebnOs0/ithome-news.git .

# 2. 重启 OpenClaw
openclaw gateway restart
```

### 手动安装

```bash
# 1. 创建技能目录
mkdir -p ~/.openclaw/workspace/skills/ithome-news/scripts

# 2. 复制本仓库的 SKILL.md 和 scripts/ 目录到对应位置

# 3. 重启 OpenClaw
openclaw gateway restart
```

## 🔧 配置

### SKILL.md 核心配置

确保 `SKILL.md` 的 YAML frontmatter 正确：

```yaml
---
name: ithome-news
skillId: ithome-news
basesDir: skills/ithome-news
description: 从 IT 之家 RSS 获取最新科技新闻。
---
```

### 触发语句

默认触发词（可在 SKILL.md 的 `## 触发` 部分自定义）：
- "看看每日新闻"
- "读每日新闻"
- "今日新闻"
- "有什么科技新闻"

## ⏰ 自动推送（Cron）

创建定时任务，每天自动推送新闻：

```bash
openclaw cron create \
  --name "daily-ithome-news" \
  --schedule "45 8 * * *" \
  --message "看看每日新闻" \
  --to "你的手机号" \
  --channel imessage
```

**时间格式**：标准 cron 表达式（`45 8 * * *` = 每天 8:45）

## 🎨 输出格式

技能返回格式示例：

```
1. 新闻标题

新闻正文内容（完整描述，包含发布时间、阅读量等）

2. 另一条新闻

另一条新闻正文

...
```

每条新闻之间空两行，标题与正文之间空一行。

## 🔨 自定义

### 修改抓取数量

默认返回 30 条，可通过参数调整：

```bash
python ~/.openclaw/workspace/skills/ithome-news/scripts/fetch_ithome_rss.py --max 10
```

### 修改数据源

编辑 `scripts/fetch_ithome_rss.py`：

```python
def fetch_rss(url="https://www.ithome.com/rss/"):
    # 替换为其他 RSS 源
    ...
```

### 过滤特定分类

在脚本的 `parse_rss()` 函数中添加过滤逻辑：

```python
# 示例：只保留包含"科技"关键词的新闻
if "科技" in title or "科技" in content:
    lines.append((title, content))
```

## 📁 文件结构

```
ithome-news/
├── SKILL.md                  # 技能配置文件（必须）
├── README.md                 # 本文档
└── scripts/
    └── fetch_ithome_rss.py   # RSS 抓取脚本
```

## 🐛 故障排除

### 技能不触发

1. 确认 `SKILL.md` 文件名和路径正确
2. 检查 YAML frontmatter 格式（3个 `---` 包裹）
3. 重启 OpenClaw: `openclaw gateway restart`
4. 查看日志: `openclaw logs --follow`

### 抓取失败

1. 检查网络连接
2. 测试 RSS 源是否可访问:
   ```bash
   curl -I https://www.ithome.com/rss/
   ```
3. 查看脚本错误输出

### Cron 不执行

```bash
# 查看所有 cron 任务
openclaw cron list

# 查看特定 cron 日志
openclaw logs --follow | grep "daily-ithome-news"

# 手动触发测试
openclaw cron run 6bea3512-0f23-4a3f-8f93-649675768a01
```

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

## 📄 许可证

MIT License - 详见 [LICENSE](LICENSE) 文件

## 🙏 致谢

- **[IT之家](https://ithome.com)** - 提供优质的科技新闻 RSS 源
- **[OpenClaw](https://openclaw.ai)** - 强大的个人 AI 助手平台

## 📮 联系

如有问题或建议，请提交 [Issue](https://github.com/ebnOs0/ithome-news/issues) 或联系维护者。

---

**维护者**: [@ebnOs0](https://github.com/ebnOs0)  
**更新日期**: 2026-04-01  
**版本**: 1.0.0
