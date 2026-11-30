---
description: Chat Heads——聊天消息前显示说话玩家的头像，纯客户端，无需配置即可工作。
tags:
  - 文档
mc_version: "1.21.1"
last_verified: 2026-11-30
doc_status: verified
comments: true
---

# 🗣️ Chat Heads 聊天头像

<span class="tag-required">客户端必装</span> · 辅助工具

| 项目 | 说明 |
| --- | --- |
| 模组 ID | `chat_heads` |
| 分类 | 辅助工具 |
| 提议人 | pic |
| 下载 | [Modrinth](https://modrinth.com/mod/chat-heads) |
| 前置 | 无（**可选**装 Cloth Config 进入设置界面） |

## 它是什么

在**每一条聊天消息前面显示发送者的玩家头像**——聊天栏不再是一堵文字墙，一眼就能认出是谁在说话。支持聊天消息、死亡消息、系统消息。

## 怎么用

**装上就行。** 无需任何按键和命令，默认配置开箱即用。

头像默认带：

- 帽子层（可以看到皮肤的第二层）、
- 阴影（在亮色聊天背景下更清晰）、
- 自动识别 `/realname` 别名（本服无此插件，可忽略）。

## 配置（可选）

装了 **Cloth Config** 后，在模组列表里点 Chat Heads 的设置即可调整：

- 头像位置（整行前 / 名字前）、偏移、大小；
- 是否 3D 化帽子层、是否显示阴影；
- 发送者识别模式（**默认 / 启发式 Only**）。

!!! warning "头像认错人了？"
    某些服务器聊天格式会让 Chat Heads 认错发送者。把识别模式改成 **Heuristic only** 通常能解决，副作用是极少数消息的头像可能不准。

!!! warning "与 OptiFine 的兼容"
    Chat Heads **不兼容较新版本的 OptiFine**（光影/优化老大哥）。本服已有完善的优化模组组合，请不要加装 OptiFine。

## 常见问题

??? question "聊天里头像不显示 / 是问号"
    - 确认客户端安装了 chat-heads 且版本匹配 1.21.1 NeoForge；
    - 皮肤未下载完成时会短暂显示占位头像，正常现象；
    - 识别模式改为 Heuristic only 再试。

??? question "其他玩家看得到我聊的头像吗？"
    看不到。这是纯客户端模组，只有你本地显示头像，服务器无需任何配置。
