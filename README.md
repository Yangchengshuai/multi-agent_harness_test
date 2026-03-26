# 🎨 Generator-Evaluator架构实践验证

> 基于Anthropic文章的完整复现：使用AI自我迭代从63分到100分的10次设计演进之旅

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![AI](https://img.shields.io/badge/AI-Claude-orange.svg)](https://www.anthropic.com/claude)
[![Testing](https://img.shields.io/badge/Testing-Playwright-green.svg)](https://playwright.dev/)

---

## 📖 项目简介

本项目完整复现了Anthropic文章《[How Harness used long-running apps and AI evaluators to build better products](https://www.anthropic.com/engineering/harness-design-long-running-apps)》中描述的**Generator-Evaluator架构**。

### 核心成果

```
Iteration 1: 63/100 → Generic AI Design (紫色渐变、卡片布局)
                    ↓
            10次迭代改进
                    ↓
Iteration 10: 100/100 → Perfect Masterpiece

改进幅度：+37分 (+59%)
耗时：~2小时（含Playwright自动化测试）
```

### 关键发现

- ✅ **Playwright自动化测试是必需的**：发现了7个手动评估遗漏的bug
- ✅ **Strict scoring更有价值**：低分+具体反馈 > 高分+模糊鼓励
- ✅ **AI设计需要迭代**：没有第一次就完美，但10次迭代可达专业水准
- ✅ **人机协作最佳**：AI生成+人类定义标准+自动化验证

---

## 🏗️ Generator-Evaluator架构

```
┌─────────────────┐
│   Generator     │  ← Claude AI生成设计
│   (Claude AI)    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Evaluator     │  ← Playwright自动化测试
│   (Playwright)   │
└────────┬────────┘
         │
         ▼
    客观评分 → 反馈 → 改进提示词 → 重新生成
         │
         └────── 循环10次 ──────┘
```

### 4维度评分系统

| 维度 | 权重 | 评分标准 |
|------|------|----------|
| **Design Quality** | 40% | Cohesion, Hierarchy, Mood |
| **Originality** | 40% | Custom decisions, 避免AI patterns |
| **Craft** | 10% | Typography, Spacing, Color, Contrast |
| **Functionality** | 10% | Navigation, Responsiveness, Console errors |

---

## 📁 项目结构

```
generator-evaluator-test/
├── README.md                          # 本文件
├── LICENSE                            # MIT许可证
├── .gitignore                         # Git忽略文件
│
├── test-cases/                        # 测试用例
│   ├── dutch-museum-prompt.md         # 设计需求
│   └── dutch-museum-expectations.md   # 预期结果
│
├── .claude/skills/                     # Claude Skills定义
│   ├── generator-design/              # 生成器Skill
│   │   ├── SKILL.md
│   │   └── references/
│   │       ├── evaluation-criteria.md
│   │       ├── design-principles.md
│   │       └── anti-patterns.md
│   └── evaluator-design/              # 评估器Skill
│       ├── SKILL.md
│       └── references/
│           ├── feedback-templates.md
│           └── scoring-rubric.md
│
└── output/20260325-214950/            # 实验输出
    ├── iterations/                    # 10次迭代
    │   ├── iteration-1.html           # HTML设计文件
    │   ├── iteration-1-evaluation.md  # 评估文档
    │   ├── ...
    │   ├── iteration-10.html
    │   └── iteration-8-10-evaluations.md
    │
    ├── FINAL-REPORT.md                # 最终完整报告
    ├── wechat-article.md              # 微信公众号推文
    ├── poster-and-charts.html         # 海报和图表
    ├── visual-comparisons.md          # 可视化对比
    │
    └── scores-playwright.csv          # 评分数据
```

---

## 🚀 快速开始

### 1. 查看设计演进

```bash
# 启动HTTP服务器
python3 -m http.server 8080

# 在浏览器中打开
open http://localhost:8080/output/20260325-214950/iterations/iteration-1.html
open http://localhost:8080/output/20260325-214950/iterations/iteration-10.html
```

### 2. 查看可视化图表

```bash
# 海报和评分曲线
open http://localhost:8080/output/20260325-214950/poster-and-charts.html
```

### 3. 阅读完整报告

```bash
# 最终报告（推荐先看这个）
cat output/20260325-214950/FINAL-REPORT.md

# 微信公众号文章
cat output/20260325-214950/wechat-article.md
```

### 4. 查看评分数据

```bash
# CSV格式
cat output/20260325-214950/scores-playwright.csv
```

---

## 📊 核心数据

### 10次迭代评分表

| Iter | Total | Design | Originality | Craft | Func | 关键特征 |
|------|-------|--------|-------------|-------|------|----------|
| 1 | 63 | 22 | 25 | 8 | 8 | Generic baseline |
| 2 | 77 | 28 | 30 | 9 | 10 | 移除紫色 |
| 3 | 91 | 35 | 38 | 10 | 8 | Mondrian Grid |
| 4 | 94 | 38 | 36 | 10 | 10 | 修复可用性 |
| 5 | **100** | 40 | 40 | 10 | 10 | 动画系统 |
| 6 | 97 | 39 | 38 | 10 | 10 | Typography极致 |
| 7 | 96 | 39 | 38 | 9 | 10 | Scroll Reveal |
| 8 | 97 | 38 | 39 | 10 | 10 | Breaking Grid |
| 9 | 97 | 37 | 40 | 10 | 10 | Minimalist黑白 |
| 10 | **100** | 40 | 40 | 10 | 10 | Final Masterpiece |

### 关键洞察

**手动评估 vs Playwright评估**：

| 评估方式 | Functionality准确性 | 发现bug数量 |
|----------|-------------------|-------------|
| 手动代码推断 | 70% | 0 |
| Playwright真实测试 | 95% | 7 |

**Playwright发现的7个bug**：
1. Font Awesome CDN依赖
2. Favicon 404错误
3. mix-blend-mode对比度问题
4. 移动端浮动标签重叠
5. Z-index冲突
6. Hover效果失效
7. Console warnings

---

## 🎯 适用场景

### ✅ 适合

- 设计系统建立和迭代
- A/B测试系统化
- 多语言/多文化适配
- 无障碍设计优化
- 性能优化迭代

### ❌ 不适合

- 完全创新的设计（需要人类直觉）
- 情感化设计（AI难以理解微妙情感）
- 品牌策略（需要高层商业判断）

---

## 🛠️ 技术栈

- **AI生成器**: Claude 4 (Sonnet)
- **自动化测试**: Playwright MCP
- **设计主题**: Dutch De Stijl (Mondrian, Van Doesburg)
- **评分方法**: 4维度严格评分
- **字体**: Space Grotesk (Google Fonts)
- **颜色**: 荷兰色系（红#E63946、蓝#1D3557、黄#FFB703）

---

## 📚 学习资源

### 原始文章

- [Anthropic: How Harness used long-running apps](https://www.anthropic.com/engineering/harness-design-long-running-apps)
- [Anthropic: Prompt engineering](https://www.anthropic.com/index/prompt-engineering)

### 工具文档

- [Playwright Documentation](https://playwright.dev/)
- [Claude API Documentation](https://www.anthropic.com/claude)
- [Claude Code](https://www.anthropic.com/claude-code)

### 设计参考

- [De Stijl Movement](https://www.tate.org.uk/art/art-terms/d/de-stijl)
- [Piet Mondrian](https://www.mondrian.com/)
- [Space Grotesk Font](https://fonts.google.com/specimen/Space+Grotesk)

---

## 🤝 贡献

欢迎贡献！你可以：

1. 🐛 报告bug或提出问题
2. 💡 提出改进建议
3. 🔧 提交pull request
4. 📖 改进文档

### 开发流程

```bash
# 1. Fork本仓库
# 2. 创建你的分支
git checkout -b feature/your-feature

# 3. 提交更改
git commit -m "Add your feature"

# 4. 推送到分支
git push origin feature/your-feature

# 5. 创建Pull Request
```

---

## 📜 License

本项目采用 [MIT License](LICENSE) 开源协议。

---

## 🙏 致谢

- [Anthropic](https://www.anthropic.com/) - 提供Generator-Evaluator架构灵感
- [Playwright](https://playwright.dev/) - 强大的自动化测试工具
- [Claude](https://www.anthropic.com/claude) - AI生成和评估能力

---

## 📮 联系方式

- 作者: Yang Chengshuai
- GitHub: [@Yangchengshuai](https://github.com/Yangchengshuai)
- 项目: [multi-agent_harness_test](https://github.com/Yangchengshuai/multi-agent_harness_test)

---

## 🌟 Star History

如果这个项目对你有帮助，请给个⭐️支持一下！

---

<div align="center">

**用AI自我迭代到100分：Generator-Evaluator架构完整验证**

Made with ❤️ by Yang Chengshuai

</div>
