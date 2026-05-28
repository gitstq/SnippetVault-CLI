<div align="center">

# 🗂️ SnippetVault

**Intelligent Code Snippet Manager**

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)]()

[English](#english) | [简体中文](#简体中文) | [繁體中文](#繁體中文)

</div>

---

<a name="english"></a>
# 🇺🇸 English

## 🎉 Introduction

**SnippetVault** is a lightweight, intelligent CLI tool designed for developers who want to efficiently manage, organize, and reuse their code snippets. Say goodbye to scattered notes and lost code fragments!

### ✨ Why SnippetVault?

- 🚀 **Lightning Fast**: Built with performance in mind, zero bloat
- 🎯 **Smart Organization**: Auto-tagging and fuzzy search
- 🎨 **Beautiful Display**: Syntax highlighting with multiple themes
- 📋 **One-Click Copy**: Instant clipboard integration
- 📊 **Usage Analytics**: Track your most-used snippets
- 🌐 **Cross-Platform**: Works on Windows, macOS, and Linux

## ✨ Core Features

| Feature | Description |
|---------|-------------|
| 📝 **Snippet Storage** | Store code snippets with metadata |
| 🏷️ **Smart Tagging** | Automatic tag suggestions + manual management |
| 🔍 **Fuzzy Search** | Find snippets by content, tags, or language |
| 🎨 **Syntax Highlighting** | 100+ languages supported with beautiful themes |
| 📋 **Clipboard Integration** | Copy snippets instantly |
| 📤 **Import/Export** | JSON format for backup and sharing |
| 📈 **Statistics Dashboard** | Visualize your snippet usage |

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

```bash
# Install from PyPI (recommended)
pip install snippetvault

# Or install from source
git clone https://github.com/gitstq/SnippetVault-CLI.git
cd SnippetVault-CLI
pip install -e .
```

### Basic Usage

```bash
# Add a new snippet
sv add

# Search snippets
sv search python

# List all snippets
sv list

# Show snippet details
sv show 1

# Copy snippet to clipboard
sv copy 1

# View statistics
sv stats
```

## 📖 Detailed Usage Guide

### Adding Snippets

Interactive mode:
```bash
sv add
```

Quick add with options:
```bash
sv add --title "Quick Sort" --language python --tags "algorithm,sorting"
```

Add from clipboard:
```bash
sv add --from-clipboard --title "Useful Function"
```

### Searching

Basic search:
```bash
sv search "function"
```

Filter by language:
```bash
sv search --language python
```

Filter by tags:
```bash
sv search --tag algorithm --tag sorting
```

### Managing Tags

List all tags:
```bash
sv tags
```

### Import/Export

Export your snippets:
```bash
sv export snippets_backup.json
```

Import snippets:
```bash
sv import- snippets_backup.json
```

## 💡 Design Philosophy

SnippetVault was built with these principles:

1. **Developer-First**: Every feature is designed for real developer workflows
2. **Zero Friction**: Minimal setup, intuitive commands
3. **Extensible**: Easy to add new features and integrations
4. **Privacy-First**: All data stored locally in SQLite

## 📦 Development

### Setup Development Environment

```bash
git clone https://github.com/gitstq/SnippetVault-CLI.git
cd SnippetVault-CLI
pip install -e ".[dev]"
```

### Running Tests

```bash
pytest
```

### Code Formatting

```bash
black snippetvault/
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'feat: Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

<a name="简体中文"></a>
# 🇨🇳 简体中文

## 🎉 项目介绍

**SnippetVault** 是一款轻量级、智能化的 CLI 工具，专为希望高效管理、组织和复用代码片段的开发者设计。告别零散的笔记和丢失的代码片段！

### ✨ 为什么选择 SnippetVault？

- 🚀 **极速体验**：以性能为核心设计，零臃肿
- 🎯 **智能组织**：自动标签和模糊搜索
- 🎨 **美观展示**：多主题语法高亮
- 📋 **一键复制**：即时剪贴板集成
- 📊 **使用分析**：追踪你最常用的代码片段
- 🌐 **跨平台**：支持 Windows、macOS 和 Linux

## ✨ 核心特性

| 特性 | 描述 |
|---------|-------------|
| 📝 **代码片段存储** | 存储带元数据的代码片段 |
| 🏷️ **智能标签** | 自动标签建议 + 手动管理 |
| 🔍 **模糊搜索** | 按内容、标签或语言查找片段 |
| 🎨 **语法高亮** | 支持 100+ 种语言，主题美观 |
| 📋 **剪贴板集成** | 即时复制片段 |
| 📤 **导入/导出** | JSON 格式备份和分享 |
| 📈 **统计面板** | 可视化代码片段使用情况 |

## 🚀 快速开始

### 环境要求

- Python 3.8 或更高版本
- pip 包管理器

### 安装

```bash
# 从 PyPI 安装（推荐）
pip install snippetvault

# 或从源码安装
git clone https://github.com/gitstq/SnippetVault-CLI.git
cd SnippetVault-CLI
pip install -e .
```

### 基本用法

```bash
# 添加新片段
sv add

# 搜索片段
sv search python

# 列出所有片段
sv list

# 显示片段详情
sv show 1

# 复制片段到剪贴板
sv copy 1

# 查看统计
sv stats
```

## 📖 详细使用指南

### 添加片段

交互模式：
```bash
sv add
```

快速添加（带参数）：
```bash
sv add --title "快速排序" --language python --tags "algorithm,sorting"
```

从剪贴板添加：
```bash
sv add --from-clipboard --title "实用函数"
```

### 搜索

基础搜索：
```bash
sv search "function"
```

按语言过滤：
```bash
sv search --language python
```

按标签过滤：
```bash
sv search --tag algorithm --tag sorting
```

### 管理标签

列出所有标签：
```bash
sv tags
```

### 导入/导出

导出片段：
```bash
sv export snippets_backup.json
```

导入片段：
```bash
sv import- snippets_backup.json
```

## 💡 设计理念

SnippetVault 遵循以下设计原则：

1. **开发者优先**：每个功能都为真实开发工作流设计
2. **零摩擦**：最小化设置，直观的命令
3. **可扩展**：易于添加新功能和集成
4. **隐私优先**：所有数据本地存储在 SQLite 中

## 📦 开发

### 设置开发环境

```bash
git clone https://github.com/gitstq/SnippetVault-CLI.git
cd SnippetVault-CLI
pip install -e ".[dev]"
```

### 运行测试

```bash
pytest
```

### 代码格式化

```bash
black snippetvault/
```

## 🤝 贡献指南

欢迎贡献！请随时提交 Pull Request。

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'feat: Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开 Pull Request

## 📄 开源协议

本项目采用 MIT 协议 - 详见 [LICENSE](LICENSE) 文件。

---

<a name="繁體中文"></a>
# 🇹🇼 繁體中文

## 🎉 專案介紹

**SnippetVault** 是一款輕量級、智慧化的 CLI 工具，專為希望高效管理、組織和複用程式碼片段的開發者設計。告別零散的筆記和遺失的程式碼片段！

### ✨ 為什麼選擇 SnippetVault？

- 🚀 **極速體驗**：以效能為核心設計，零臃腫
- 🎯 **智慧組織**：自動標籤和模糊搜尋
- 🎨 **美觀展示**：多主題語法高亮
- 📋 **一鍵複製**：即時剪貼簿整合
- 📊 **使用分析**：追蹤你最常用的程式碼片段
- 🌐 **跨平台**：支援 Windows、macOS 和 Linux

## ✨ 核心特性

| 特性 | 描述 |
|---------|-------------|
| 📝 **程式碼片段儲存** | 儲存帶元資料的程式碼片段 |
| 🏷️ **智慧標籤** | 自動標籤建議 + 手動管理 |
| 🔍 **模糊搜尋** | 按內容、標籤或語言查詢片段 |
| 🎨 **語法高亮** | 支援 100+ 種語言，主題美觀 |
| 📋 **剪貼簿整合** | 即時複製片段 |
| 📤 **匯入/匯出** | JSON 格式備份和分享 |
| 📈 **統計面板** | 視覺化程式碼片段使用情況 |

## 🚀 快速開始

### 環境要求

- Python 3.8 或更高版本
- pip 套件管理器

### 安裝

```bash
# 從 PyPI 安裝（推薦）
pip install snippetvault

# 或從原始碼安裝
git clone https://github.com/gitstq/SnippetVault-CLI.git
cd SnippetVault-CLI
pip install -e .
```

### 基本用法

```bash
# 新增片段
sv add

# 搜尋片段
sv search python

# 列出所有片段
sv list

# 顯示片段詳情
sv show 1

# 複製片段到剪貼簿
sv copy 1

# 檢視統計
sv stats
```

## 📖 詳細使用指南

### 新增片段

互動模式：
```bash
sv add
```

快速新增（帶參數）：
```bash
sv add --title "快速排序" --language python --tags "algorithm,sorting"
```

從剪貼簿新增：
```bash
sv add --from-clipboard --title "實用函式"
```

### 搜尋

基礎搜尋：
```bash
sv search "function"
```

按語言過濾：
```bash
sv search --language python
```

按標籤過濾：
```bash
sv search --tag algorithm --tag sorting
```

### 管理標籤

列出所有標籤：
```bash
sv tags
```

### 匯入/匯出

匯出片段：
```bash
sv export snippets_backup.json
```

匯入片段：
```bash
sv import- snippets_backup.json
```

## 💡 設計理念

SnippetVault 遵循以下設計原則：

1. **開發者優先**：每個功能都為真實開發工作流設計
2. **零摩擦**：最小化設定，直觀的命令
3. **可擴充套件**：易於新增新功能和整合
4. **隱私優先**：所有資料本地儲存在 SQLite 中

## 📦 開發

### 設定開發環境

```bash
git clone https://github.com/gitstq/SnippetVault-CLI.git
cd SnippetVault-CLI
pip install -e ".[dev]"
```

### 執行測試

```bash
pytest
```

### 程式碼格式化

```bash
black snippetvault/
```

## 🤝 貢獻指南

歡迎貢獻！請隨時提交 Pull Request。

1. Fork 本倉庫
2. 建立特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'feat: Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 開啟 Pull Request

## 📄 開源協議

本專案採用 MIT 協議 - 詳見 [LICENSE](LICENSE) 檔案。
