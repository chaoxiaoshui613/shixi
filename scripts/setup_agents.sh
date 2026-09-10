#!/usr/bin/env bash
# ============================================================================
# setup_agents.sh - 一键配置 Pi Agent 与 Claude Code CLI (Linux / macOS)
#
# 用途：把 doc2geo 项目迁移到新环境后，一条命令配好 Agent 监督修复依赖的
#       Pi Agent (@earendil-works/pi-coding-agent) 和 Claude Code CLI。
#
# 完成的内容：
#   1. 检查 Node.js / npm / npx
#   2. 写入 ~/.pi/agent/models.json          （Pi Agent 的 doc2geo provider）
#   3. 安装 Claude Code CLI                    （npm install -g @anthropic-ai/claude-code）
#   4. 写入 ~/.claude/settings.json            （Claude 的 ANTHROPIC_* 环境变量）
#   5. 可选：分别用一句 prompt 验证两个智能体能正常调用 LLM
#
# 用法：
#   bash scripts/setup_agents.sh
#   bash scripts/setup_agents.sh --skip-verify
#   LLM_BASE_URL=http://x:3000 LLM_API_KEY=sk-xxx LLM_MODEL=deepseek-v4-flash bash scripts/setup_agents.sh
#
# 配置优先级：环境变量(LLM_BASE_URL/LLM_API_KEY/LLM_MODEL) > .env/.env1 > 内置默认
# ============================================================================

set -euo pipefail

# --- 参数解析 ---
SKIP_VERIFY=0
for arg in "$@"; do
  case "$arg" in
    --skip-verify) SKIP_VERIFY=1 ;;
    *) echo "未知参数: $arg" >&2; exit 1 ;;
  esac
done

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"
HOME_DIR="${HOME:-$USERPROFILE}"

step()  { printf '\033[36m==> %s\033[0m\n' "$1"; }
ok()    { printf '\033[32m    [OK] %s\033[0m\n' "$1"; }
warn()  { printf '\033[33m    [WARN] %s\033[0m\n' "$1"; }
err()   { printf '\033[31m    [ERROR] %s\033[0m\n' "$1"; }

# ---------------------------------------------------------------------------
# 1. 读取 .env / .env1 中的 LLM 配置
# ---------------------------------------------------------------------------
extract_env() {
  # $1=文件路径  $2=键名
  [ -f "$1" ] || return 0
  sed -n "s/^[[:space:]]*${2}[[:space:]]*=[[:space:]]*//p" "$1" | head -n 1 \
    | sed -e 's/^"//' -e 's/"$//' -e "s/^'//" -e "s/'$//"
}

get_config() {
  # $1=环境变量名  $2=dotenv键名  $3=默认值
  local v
  v="${!1:-}"
  [ -n "$v" ] && { echo "$v"; return 0; }
  for f in "$PROJECT_ROOT/.env" "$PROJECT_ROOT/.env1"; do
    v="$(extract_env "$f" "$2")"
    [ -n "$v" ] && { echo "$v"; return 0; }
  done
  echo "$3"
}

BASE_URL="$(get_config LLM_BASE_URL DOC2GEO_API_URL '')"
API_KEY="$(get_config  LLM_API_KEY  DOC2GEO_API_KEY  '')"
MODEL="$(get_config    LLM_MODEL    DOC2GEO_MODEL    'deepseek-v4-flash')"

if [ -z "$BASE_URL" ]; then
  BASE_URL="http://192.168.77.99:3000"
  warn "未找到 LLM 地址，回退到默认 $BASE_URL（迁移后请用 LLM_BASE_URL 或 .env 覆盖）"
fi
BASE_URL="${BASE_URL%/}"

if [ -z "$API_KEY" ]; then
  warn "未找到 LLM Key，将写入占位符。请稍后手动填回 ~/.pi/agent/models.json 和 ~/.claude/settings.json"
  API_KEY="sk-REPLACE_ME"
fi

step "使用配置: baseUrl=$BASE_URL   model=$MODEL   key=${API_KEY:0:8}..."

# ---------------------------------------------------------------------------
# 2. 检查 Node.js / npm
# ---------------------------------------------------------------------------
step "检查 Node.js 和 npm"
command -v node >/dev/null 2>&1 || { err "未检测到 Node.js，请先安装 Node.js 18+"; exit 1; }
command -v npm  >/dev/null 2>&1 || { err "未检测到 npm，请先安装 Node.js 18+"; exit 1; }
ok "node $(node --version)"
ok "npm  $(npm --version)"

# ---------------------------------------------------------------------------
# 3. 写入 Pi Agent 配置 ~/.pi/agent/models.json
# ---------------------------------------------------------------------------
step "配置 Pi Agent (~/.pi/agent/models.json)"
PI_DIR="$HOME_DIR/.pi/agent"
PI_FILE="$PI_DIR/models.json"
mkdir -p "$PI_DIR"
[ -f "$PI_FILE" ] && cp "$PI_FILE" "$PI_FILE.bak.$(date +%Y%m%d_%H%M%S)"

PI_BASE="$BASE_URL"
case "$PI_BASE" in
  */v1) : ;;
  *) PI_BASE="$PI_BASE/v1" ;;
esac

cat > "$PI_FILE" <<EOF
{
  "providers": {
    "doc2geo": {
      "baseUrl": "$PI_BASE",
      "api": "openai-completions",
      "apiKey": "$API_KEY",
      "authHeader": true,
      "compat": {
        "supportsDeveloperRole": false,
        "supportsReasoningEffort": false
      },
      "models": [
        {
          "id": "$MODEL",
          "name": "doc2geo $MODEL",
          "reasoning": false,
          "input": ["text"],
          "contextWindow": 128000,
          "maxTokens": 8192,
          "cost": {
            "input": 0,
            "output": 0,
            "cacheRead": 0,
            "cacheWrite": 0
          }
        }
      ]
    }
  }
}
EOF
ok "已写入 $PI_FILE"

# ---------------------------------------------------------------------------
# 4. 安装 Claude Code CLI
# ---------------------------------------------------------------------------
step "安装 Claude Code CLI (@anthropic-ai/claude-code)"
npm install -g @anthropic-ai/claude-code
ok "Claude Code CLI 安装完成"

# ---------------------------------------------------------------------------
# 5. 写入 Claude Code 配置 ~/.claude/settings.json
# ---------------------------------------------------------------------------
step "配置 Claude Code (~/.claude/settings.json)"
CLAUDE_DIR="$HOME_DIR/.claude"
CLAUDE_FILE="$CLAUDE_DIR/settings.json"
mkdir -p "$CLAUDE_DIR"
[ -f "$CLAUDE_FILE" ] && cp "$CLAUDE_FILE" "$CLAUDE_FILE.bak.$(date +%Y%m%d_%H%M%S)"

CLAUDE_BASE="${BASE_URL%/v1}"

cat > "$CLAUDE_FILE" <<EOF
{
  "env": {
    "ANTHROPIC_BASE_URL": "$CLAUDE_BASE",
    "ANTHROPIC_AUTH_TOKEN": "$API_KEY",
    "ANTHROPIC_MODEL": "$MODEL",
    "ANTHROPIC_DEFAULT_OPUS_MODEL": "$MODEL",
    "ANTHROPIC_DEFAULT_SONNET_MODEL": "$MODEL",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "$MODEL"
  },
  "theme": "dark"
}
EOF
ok "已写入 $CLAUDE_FILE"

# ---------------------------------------------------------------------------
# 6. 可选验证
# ---------------------------------------------------------------------------
if [ "$SKIP_VERIFY" -eq 1 ]; then
  step "跳过验证（--skip-verify）。配置完成。"
  printf '\n  使用方式：\n'
  printf '    python -m ingest.agent --client-dir clients/<client> --allow-pi            # 用 Pi\n'
  printf '    python -m ingest.agent --client-dir clients/<client> --repair-backend claude --allow-claude  # 用 Claude\n'
  exit 0
fi

step "验证 Pi Agent ..."
if timeout 60 npx -y @earendil-works/pi-coding-agent --provider doc2geo --model "$MODEL" --thinking off -p "reply OK" >/dev/null 2>&1; then
  ok "Pi Agent 验证通过"
else
  warn "Pi Agent 验证未通过（可能是网络/超时，配置已就绪，请手动确认）"
fi

step "验证 Claude Code ..."
if timeout 60 claude -p "reply OK" --model "$MODEL" >/dev/null 2>&1; then
  ok "Claude Code 验证通过"
else
  warn "Claude Code 验证未通过（请确认 LLM 地址与 Key 可用）"
fi

printf '\n全部完成。两个 Agent 已配置好。若验证告警，请检查 baseUrl / key / 网络连通性。\n'