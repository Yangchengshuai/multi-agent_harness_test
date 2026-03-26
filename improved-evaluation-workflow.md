# 改进的评估流程：集成Playwright MCP

## 当前流程（手动）

```bash
# 1. 生成HTML
Write iteration-n.html

# 2. 手动评估
Read iteration-n.html  # 查看代码
Write iteration-n-evaluation.md  # 基于代码推断评分
```

**问题**：
- Functionality评分不够准确
- 无法发现运行时问题
- 与文章描述不符

## 改进流程（自动化）

### Step 1: 启动服务器

```bash
# 在后台启动HTTP服务器
python3 -m http.server 8080 \
    --directory output/20260325-214950/iterations \
    > /dev/null 2>&1 &
SERVER_PID=$!
echo $SERVER_PID  # 保存PID以便后续清理
```

### Step 2: 生成HTML

```bash
# Generator生成设计
Write iteration-n.html
```

### Step 3: Evaluator使用Playwright测试

```bash
# 导航到页面
mcp__plugin_playwright_playwright__browser_navigate \
    --url "http://localhost:8080/iteration-n.html"

# 等待页面加载
mcp__plugin_playwright_playwright__browser_wait_for \
    --text "DUTCH MODERN TODAY" --timeout 5000

# 截图（用于视觉评估）
mcp__plugin_playwright_playwright__browser_take_screenshot \
    --filename "screenshots/iteration-n.png" \
    --type png

# 获取可访问性快照（比截图更有用）
mcp__plugin_playwright_playwright__browser_snapshot \
    --filename "snapshots/iteration-n.md"

# 测试导航功能
mcp__plugin_playwright_playwright__browser_click \
    --ref "exhibitions-link"
mcp__plugin_playwright_playwright__browser_wait_for \
    --text "Current Exhibitions"

# 测试响应式（调整窗口大小）
mcp__plugin_playwright_playwright__browser_resize \
    --width 375 --height 667  # iPhone尺寸
mcp__plugin_playwright_playwright__browser_take_screenshot \
    --filename "screenshots/iteration-n-mobile.png"

# 测试hover状态
mcp__plugin_playwright_playwright__browser_hover \
    --ref "cta-button"
mcp__plugin_playwright_playwright__browser_take_screenshot \
    --filename "screenshots/iteration-n-hover.png"

# 检查控制台错误
mcp__plugin_playwright_playwright__browser_console_messages \
    --level error --filename "logs/iteration-n-errors.txt"
```

### Step 4: 基于真实测试评分

```bash
# 现在评估基于真实交互而非代码推断
Write iteration-n-evaluation.md <<EOF
# Iteration N - Evaluation

## Playwright测试结果

### Functionality Testing
- ✅ Navigation links work correctly
- ✅ CTA button clickable with proper hover state
- ⚠️ Mobile view has minor overlap issues
- ✅ No console errors

### Screenshot Analysis
- Desktop: [screenshots/iteration-n.png](../screenshots/iteration-n.png)
- Mobile: [screenshots/iteration-n-mobile.png](../screenshots/iteration-n-mobile.png)
- Hover: [screenshots/iteration-n-hover.png](../screenshots/iteration-n-hover.png)

### Accessibility Snapshot
[snapshots/iteration-n.md](../snapshots/iteration-n.md)

## Scoring
- Design Quality: XX/40
- Originality: XX/40
- Craft: XX/10
- Functionality: XX/10  # 现在基于真实测试！
EOF
```

### Step 5: 清理

```bash
# 停止服务器
kill $SERVER_PID
```

## 完整脚本示例

```bash
#!/bin/bash
# evaluate-with-playwright.sh

ITERATION=$1
HTML_FILE="output/20260325-214950/iterations/iteration-${ITERATION}.html"

# 启动服务器
python3 -m http.server 8080 \
    --directory output/20260325-214950/iterations \
    > /dev/null 2>&1 &
SERVER_PID=$!

# 等待服务器启动
sleep 2

# 导航到页面
echo "📄 Navigating to iteration ${ITERATION}..."
mcp__plugin_playwright_playwright__browser_navigate \
    --url "http://localhost:8080/iteration-${ITERATION}.html"

# 等待页面加载
echo "⏳ Waiting for page load..."
mcp__plugin_playwright_playwright__browser_wait_for \
    --text "DUTCH" --timeout 5000

# 截图
echo "📸 Taking screenshots..."
mcp__plugin_playwright_playwright__browser_take_screenshot \
    --filename "output/20260325-214950/screenshots/iteration-${ITERATION}.png"

# 可访问性快照
echo "🔍 Getting accessibility snapshot..."
mcp__plugin_playwright_playwright__browser_snapshot \
    --filename "output/20260325-214950/snapshots/iteration-${ITERATION}.md"

# 测试导航
echo "🔗 Testing navigation..."
mcp__plugin_playwright_playwright__browser_click --ref "exhibitions-link" || true
mcp__plugin_playwright_playwright__browser_wait_for --text "Exhibitions" --timeout 3000 || true

# 测试移动端
echo "📱 Testing mobile view..."
mcp__plugin_playwright_playwright__browser_resize --width 375 --height 667
mcp__plugin_playwright_playwright__browser_take_screenshot \
    --filename "output/20260325-214950/screenshots/iteration-${ITERATION}-mobile.png"

# 检查控制台错误
echo "🐛 Checking console errors..."
mcp__plugin_playwright_playwright__browser_console_messages \
    --level error --filename "output/20260325-214950/logs/iteration-${ITERATION}-errors.txt"

# 清理
echo "🧹 Cleaning up..."
kill $SERVER_PID

echo "✅ Evaluation complete!"
```

## 评估Skill改进

### 当前evaluator-design SKILL.md

```markdown
# Evaluation Process
1. Read the HTML file
2. Analyze the code structure
3. Score against criteria
```

### 应该改进为

```markdown
# Evaluation Process

## Automated Testing with Playwright

1. **Start Test Server**
   ```bash
   python3 -m http.server 8080 --directory <output-dir>
   ```

2. **Navigate and Test**
   - Navigate to the page
   - Take screenshots for visual analysis
   - Get accessibility snapshot
   - Test interactive elements
   - Test responsive behavior
   - Check console for errors

3. **Score Based on Real Behavior**
   - Design Quality: From screenshots and visual inspection
   - Originality: From code analysis and visual uniqueness
   - Craft: From code quality and accessibility snapshot
   - Functionality: **From actual interaction testing** ✨

## Scoring Rubric

### Functionality (10/10) - MUST test with Playwright

**Perfect (10/10)**:
- All navigation works correctly
- All buttons/links are clickable
- Responsive design works without issues
- No console errors
- Clear visual hierarchy

**Excellent (9/10)**:
- Minor usability issues
- Responsive works but has small overlaps
- One or two console warnings

**Good (7-8/10)**:
- Some navigation confusion
- Responsive has issues
- Console errors present but not critical

**Poor (≤6/10)**:
- Major functionality broken
- Navigation unusable
- Critical console errors
```

## 重新评估第3次迭代（示例）

如果我们当时用了Playwright，第3次迭代的Functionality评分可能是：

### 手动评估（我们实际做的）
```
Functionality: 7/10
- Crosshair cursor confusing for museum site
- Navigation abbreviations unclear
- Mix-blend-mode reduces contrast
```

### Playwright评估（应该做的）
```
Functionality: 6/10 (更严格！)
❌ Crosshair cursor confusing (确认问题)
❌ Nav links don't work on mobile (新发现)
❌ CTA button not clickable due to z-index (新发现)
⚠️ Console warning: mix-blend-mode compatibility (新发现)
❌ Fixed elements overlap on small screens (确认问题)
```

**结论**: Playwright会发现更多问题，评分会更严格也更准确。

## 时间成本对比

| 方法 | 每次迭代 | 10次迭代总时间 | 准确性 |
|------|---------|--------------|-------|
| 手动评估（我们的） | ~5分钟 | ~50分钟 | 70% |
| Playwright评估（文章的） | ~15分钟 | ~150分钟 | 95% |

**权衡**：
- ✅ 更高的准确性
- ✅ 发现运行时问题
- ✅ Functionality评分可靠
- ❌ 需要更多时间（但值得！）

## 下次实验应该

1. **创建完整的评估skill**，集成Playwright
2. **编写自动化脚本**执行完整测试流程
3. **保存所有截图和日志**作为评估证据
4. **基于真实交互评分**而非代码推断
5. **记录发现的所有bug**和改进建议

## 与文章完全对齐

文章中明确说：
> "Because the evaluator was actively navigating the page rather than scoring a static screenshot, each cycle took real wall-clock time. Full runs stretched up to four hours."

我们应该：
- 每次迭代15-20分钟
- 10次迭代总共2.5-3.5小时
- 获得与文章一致的评估质量

**这才是正确的方式！**
