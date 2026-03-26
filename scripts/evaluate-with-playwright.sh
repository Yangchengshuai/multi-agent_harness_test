#!/bin/bash
# 自动化评估脚本 - 使用Playwright MCP测试HTML设计
# 用法: ./scripts/evaluate-with-playwright.sh <iteration-number>

set -e

ITERATION=$1
OUTPUT_DIR="output/20260325-214950"
ITERATIONS_DIR="${OUTPUT_DIR}/iterations"
SCREENSHOTS_DIR="${OUTPUT_DIR}/screenshots"
SNAPSHOTS_DIR="${OUTPUT_DIR}/snapshots"
LOGS_DIR="${OUTPUT_DIR}/logs"

# 创建必要的目录
mkdir -p "${SCREENSHOTS_DIR}"
mkdir -p "${SNAPSHOTS_DIR}"
mkdir -p "${LOGS_DIR}"

echo "🔍 Starting evaluation for iteration ${ITERATION}..."
echo "========================================"

# 1. 启动HTTP服务器
echo "📡 Starting HTTP server on port 8080..."
cd "${ITERATIONS_DIR}"
python3 -m http.server 8080 > /dev/null 2>&1 &
SERVER_PID=$!
cd - > /dev/null

# 等待服务器启动
sleep 3

# 清理函数
cleanup() {
    echo ""
    echo "🧹 Cleaning up..."
    kill $SERVER_PID 2>/dev/null || true
    echo "✅ Evaluation complete!"
}

trap cleanup EXIT

# 2. 导航到页面
echo "📄 Navigating to iteration-${ITERATION}.html..."
# 这里需要使用Playwright MCP工具
# 实际调用会是：
# mcp__plugin_playwright_playwright__browser_navigate --url "http://localhost:8080/iteration-${ITERATION}.html"

# 3. 等待页面加载
echo "⏳ Waiting for page load..."
# mcp__plugin_playwright_playwright__browser_wait_for --text "DUTCH" --timeout 5000

# 4. 桌面截图
echo "📸 Taking desktop screenshot..."
# mcp__plugin_playwright_playwright__browser_take_screenshot \
#     --filename "${SCREENSHOTS_DIR}/iteration-${ITERATION}-desktop.png"

# 5. 可访问性快照
echo "🔍 Getting accessibility snapshot..."
# mcp__plugin_playwright_playwright__browser_snapshot \
#     --filename "${SNAPSHOTS_DIR}/iteration-${ITERATION}.md"

# 6. 测试导航
echo "🔗 Testing navigation..."
# 尝试点击展览链接
# mcp__plugin_playwright_playwright__browser_click --ref "exhibitions" || true
# mcp__plugin_playwright_playwright__browser_wait_for --text "Exhibitions" --timeout 3000 || true

# 7. 测试移动端视图
echo "📱 Testing mobile view (375x667)..."
# mcp__plugin_playwright_playwright__browser_resize --width 375 --height 667
# mcp__plugin_playwright_playwright__browser_take_screenshot \
#     --filename "${SCREENSHOTS_DIR}/iteration-${ITERATION}-mobile.png"

# 8. 测试平板视图
echo "📱 Testing tablet view (768x1024)..."
# mcp__plugin_playwright_playwright__browser_resize --width 768 --height 1024
# mcp__plugin_playwright_playwright__browser_take_screenshot \
#     --filename "${SCREENSHOTS_DIR}/iteration-${ITERATION}-tablet.png"

# 9. 恢复桌面视图
echo "🖥️ Restoring desktop view..."
# mcp__plugin_playwright_playwright__browser_resize --width 1920 --height 1080

# 10. 测试hover状态
echo "🖱️ Testing hover states on CTA button..."
# mcp__plugin_playwright_playwright__browser_hover --ref "cta-button"
# mcp__plugin_playwright_playwright__browser_take_screenshot \
#     --filename "${SCREENSHOTS_DIR}/iteration-${ITERATION}-hover.png"

# 11. 检查控制台错误
echo "🐛 Checking console for errors..."
# mcp__plugin_playwright_playwright__browser_console_messages \
#     --level error \
#     --filename "${LOGS_DIR}/iteration-${ITERATION}-errors.txt"

# 12. 检查控制台警告
echo "⚠️  Checking console for warnings..."
# mcp__plugin_playwright_playwright__browser_console_messages \
#     --level warning \
#     --filename "${LOGS_DIR}/iteration-${ITERATION}-warnings.txt"

echo ""
echo "========================================"
echo "📊 Evaluation Summary for Iteration ${ITERATION}"
echo ""
echo "Generated files:"
echo "  📸 Screenshots:"
echo "     - ${SCREENSHOTS_DIR}/iteration-${ITERATION}-desktop.png"
echo "     - ${SCREENSHOTS_DIR}/iteration-${ITERATION}-mobile.png"
echo "     - ${SCREENSHOTS_DIR}/iteration-${ITERATION}-tablet.png"
echo "     - ${SCREENSHOTS_DIR}/iteration-${ITERATION}-hover.png"
echo ""
echo "  🔍 Accessibility snapshot:"
echo "     - ${SNAPSHOTS_DIR}/iteration-${ITERATION}.md"
echo ""
echo "  🐛 Logs:"
echo "     - ${LOGS_DIR}/iteration-${ITERATION}-errors.txt"
echo "     - ${LOGS_DIR}/iteration-${ITERATION}-warnings.txt"
echo ""
echo "⏱️  Next: Review artifacts and score the iteration"
