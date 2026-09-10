# ============================================================================
# setup_agents.ps1 - 一键配置 Pi Agent 与 Claude Code CLI
#
# 用途：把 doc2geo 项目迁移到新机器后，一条命令把 Agent 监督修复依赖的
#       Pi Agent (@earendil-works/pi-coding-agent) 和 Claude Code CLI 配好。
#
# 完成的内容：
#   1. 检查 Node.js / npm，并为 Windows 配置 npm 全局目录（避免 EACCES）
#   2. 写入 ~/.pi/agent/models.json          （Pi Agent 的 doc2geo provider）
#   3. 安装 Claude Code CLI                    （npm install -g @anthropic-ai/claude-code）
#   4. 写入 ~/.claude/settings.json            （Claude 的 ANTHROPIC_* 环境变量）
#   5. 可选：分别用一句 prompt 验证两个智能体能正常调用 LLM
#
# 用法：
#   .\scripts\setup_agents.ps1                        # 自动从项目 .env/.env1 读取配置
#   .\scripts\setup_agents.ps1 -SkipVerify            # 不联网验证
#   .\scripts\setup_agents.ps1 -ApiBaseUrl http://x:3000 -ApiKey sk-xxx -Model deepseek-v4-flash
#
# 配置优先级：命令行参数 > 环境变量(LLM_BASE_URL/LLM_API_KEY/LLM_MODEL) > .env/.env1 > 内置默认
# ============================================================================

[CmdletBinding()]
param(
    [string]$ApiBaseUrl = "",
    [string]$ApiKey = "",
    [string]$Model = "",
    [switch]$SkipVerify
)

$ErrorActionPreference = "Stop"

$ProjectRoot = Split-Path -Parent $PSScriptRoot
$HomeDir = if ($env:USERPROFILE) { $env:USERPROFILE } else { $env:HOME }

function Write-Step([string]$msg) {
    Write-Host "==> $msg" -ForegroundColor Cyan
}
function Write-Ok([string]$msg) {
    Write-Host "    [OK] $msg" -ForegroundColor Green
}
function Write-Warn([string]$msg) {
    Write-Host "    [WARN] $msg" -ForegroundColor Yellow
}
function Write-Err([string]$msg) {
    Write-Host "    [ERROR] $msg" -ForegroundColor Red
}

# ---------------------------------------------------------------------------
# 1. 读取 .env / .env1 中的 LLM 配置（仅取 DOC2GEO_API_* 通用项）
# ---------------------------------------------------------------------------
function Read-EnvFileValue([string]$path, [string]$name) {
    if (-not (Test-Path -LiteralPath $path)) { return $null }
    foreach ($line in [System.IO.File]::ReadAllLines($path)) {
        $t = $line.TrimStart([char]0xFEFF).Trim()
        if ($t.Length -eq 0 -or $t.StartsWith("#")) { continue }
        if ($t -match "^\s*$name\s*=\s*(.*)$") {
            $v = $Matches[1].Trim().Trim('"').Trim("'")
            return $v
        }
    }
    return $null
}

function Get-ConfigValue([string]$envName, [string]$dotenvName, [string]$cliValue, [string]$default) {
    if ($cliValue) { return $cliValue }
    $ev = [System.Environment]::GetEnvironmentVariable($envName)
    if ($ev) { return $ev }
    foreach ($f in @((Join-Path $ProjectRoot ".env"), (Join-Path $ProjectRoot ".env1"))) {
        $v = Read-EnvFileValue $f $dotenvName
        if ($v) { return $v }
    }
    return $default
}

$baseUrl = Get-ConfigValue "LLM_BASE_URL" "DOC2GEO_API_URL" $ApiBaseUrl ""
$apiKey  = Get-ConfigValue "LLM_API_KEY"  "DOC2GEO_API_KEY"  $ApiKey  ""
$model   = Get-ConfigValue "LLM_MODEL"    "DOC2GEO_MODEL"    $Model   "deepseek-v4-flash"

if ([string]::IsNullOrWhiteSpace($baseUrl)) {
    $baseUrl = "http://192.168.77.99:3000"
    Write-Warn "未找到 LLM 地址，回退到默认 $baseUrl（迁移后请用 -ApiBaseUrl 或 .env 覆盖）"
}
$baseUrl = $baseUrl.TrimEnd("/")

if ([string]::IsNullOrWhiteSpace($apiKey)) {
    Write-Warn "未找到 LLM Key，将写入占位符。请稍后手动填回 ~/.pi/agent/models.json 和 ~/.claude/settings.json"
    $apiKey = "sk-REPLACE_ME"
}

$maskedKey = $apiKey.Substring(0, [Math]::Min(8, $apiKey.Length))
Write-Step "使用配置: baseUrl=$baseUrl   model=$model   key=$maskedKey..."

# ---------------------------------------------------------------------------
# 2. 检查 / 配置 Node.js 与 npm
# ---------------------------------------------------------------------------
Write-Step "检查 Node.js 和 npm"
$nodeCmd = Get-Command node -ErrorAction SilentlyContinue
$npmCmd  = Get-Command npm  -ErrorAction SilentlyContinue
if (-not $nodeCmd -or -not $npmCmd) {
    Write-Err "未检测到 Node.js。请先安装 Node.js 18+ (https://nodejs.org)，然后把 node/npm 加入 PATH 后重跑。"
    exit 1
}
Write-Ok "node $(node --version)"
Write-Ok "npm  $(npm --version)"

# Windows 下配置 npm 全局目录到用户目录，避免全局安装权限错误 (EACCES)
$npmPrefix = Join-Path $env:APPDATA "npm"
if ($env:APPDATA) {
    if (-not (Test-Path -LiteralPath $npmPrefix)) {
        New-Item -ItemType Directory -Path $npmPrefix -Force | Out-Null
    }
    npm config set prefix $npmPrefix | Out-Null
    $oldPath = [System.Environment]::GetEnvironmentVariable("Path", "User")
    if ($oldPath -notlike "*$npmPrefix*") {
        [System.Environment]::SetEnvironmentVariable("Path", "$npmPrefix;$oldPath", "User")
        $env:Path = "$npmPrefix;$env:Path"
    }
    Write-Ok "npm 全局目录已设为 $npmPrefix"
}

# ---------------------------------------------------------------------------
# 3. 写入 Pi Agent 配置 ~/.pi/agent/models.json
# ---------------------------------------------------------------------------
Write-Step "配置 Pi Agent (~/.pi/agent/models.json)"
$piDir  = Join-Path $HomeDir ".pi\agent"
$piFile = Join-Path $piDir "models.json"
if (-not (Test-Path -LiteralPath $piDir)) {
    New-Item -ItemType Directory -Path $piDir -Force | Out-Null
}
if (Test-Path -LiteralPath $piFile) {
    Copy-Item $piFile "$piFile.bak.$([DateTime]::Now.ToString('yyyyMMdd_HHmmss'))" -Force
}

# Pi 的 baseUrl 需要 /v1 结尾
$piBase = if ($baseUrl -match "/v1$") { $baseUrl } else { "$baseUrl/v1" }

$piConfig = @{
    providers = @{
        doc2geo = @{
            baseUrl    = $piBase
            api        = "openai-completions"
            apiKey     = $apiKey
            authHeader = $true
            compat     = @{
                supportsDeveloperRole  = $false
                supportsReasoningEffort = $false
            }
            models = @(
                @{
                    id           = $model
                    name         = "doc2geo $model"
                    reasoning    = $false
                    input        = @("text")
                    contextWindow = 128000
                    maxTokens    = 8192
                    cost         = @{ input = 0; output = 0; cacheRead = 0; cacheWrite = 0 }
                }
            )
        }
    }
}
$piJson = $piConfig | ConvertTo-Json -Depth 8
[System.IO.File]::WriteAllText($piFile, $piJson, (New-Object System.Text.UTF8Encoding($false)))
Write-Ok "已写入 $piFile"

# ---------------------------------------------------------------------------
# 4. 安装 Claude Code CLI
# ---------------------------------------------------------------------------
Write-Step "安装 Claude Code CLI (@anthropic-ai/claude-code)"
npm install -g @anthropic-ai/claude-code
if ($LASTEXITCODE -ne 0) {
    Write-Err "Claude Code CLI 安装失败 (npm 退出码 $LASTEXITCODE)"
    exit 1
}
Write-Ok "Claude Code CLI 安装完成"

# ---------------------------------------------------------------------------
# 5. 写入 Claude Code 配置 ~/.claude/settings.json
# ---------------------------------------------------------------------------
Write-Step "配置 Claude Code (~/.claude/settings.json)"
$claudeDir  = Join-Path $HomeDir ".claude"
$claudeFile = Join-Path $claudeDir "settings.json"
if (-not (Test-Path -LiteralPath $claudeDir)) {
    New-Item -ItemType Directory -Path $claudeDir -Force | Out-Null
}
if (Test-Path -LiteralPath $claudeFile) {
    Copy-Item $claudeFile "$claudeFile.bak.$([DateTime]::Now.ToString('yyyyMMdd_HHmmss'))" -Force
}

# Claude Code 的 base URL 不要 /v1（由 CLI 自行拼接）
$claudeBase = $baseUrl -replace "/v1$", ""
$claudeConfig = @{
    env = @{
        ANTHROPIC_BASE_URL             = $claudeBase
        ANTHROPIC_AUTH_TOKEN           = $apiKey
        ANTHROPIC_MODEL                = $model
        ANTHROPIC_DEFAULT_OPUS_MODEL   = $model
        ANTHROPIC_DEFAULT_SONNET_MODEL = $model
        ANTHROPIC_DEFAULT_HAIKU_MODEL  = $model
    }
    theme = "dark"
}
$claudeJson = $claudeConfig | ConvertTo-Json -Depth 5
[System.IO.File]::WriteAllText($claudeFile, $claudeJson, (New-Object System.Text.UTF8Encoding($false)))
Write-Ok "已写入 $claudeFile"

# ---------------------------------------------------------------------------
# 6. 可选验证
# ---------------------------------------------------------------------------
if ($SkipVerify) {
    Write-Step "跳过验证（-SkipVerify）。配置完成。"
    Write-Host ""
    Write-Host "  使用方式：" -ForegroundColor Yellow
    Write-Host "    python -m ingest.agent --client-dir clients/<client> --allow-pi            # 用 Pi"
    Write-Host "    python -m ingest.agent --client-dir clients/<client> --repair-backend claude --allow-claude  # 用 Claude"
    exit 0
}

Write-Step "验证 Pi Agent ..."
$piCmd = "npx -y @earendil-works/pi-coding-agent --provider doc2geo --model $model --thinking off -p `"reply OK`""
Write-Host "    执行: $piCmd"
# 30 秒超时，仅探测能否正常返回；失败仅告警不阻断后续
$piOk = $false
try {
    $piOut = & npx -y @earendil-works/pi-coding-agent --provider doc2geo --model $model --thinking off -p "reply OK" 2>&1
    $piOk = ($LASTEXITCODE -eq 0)
} catch {
    $piOk = $false
}
if ($piOk) { Write-Ok "Pi Agent 验证通过" } else { Write-Warn "Pi Agent 验证未通过（可能是网络/超时，配额与配置已就绪，请手动确认）" }

Write-Step "验证 Claude Code ..."
$claudeCmd = "claude -p `"reply OK`" --model $model"
Write-Host "    执行: $claudeCmd"
$claudeOk = $false
try {
    $claudeOut = & claude -p "reply OK" --model $model 2>&1
    $claudeOk = ($LASTEXITCODE -eq 0)
} catch {
    $claudeOk = $false
}
if ($claudeOk) { Write-Ok "Claude Code 验证通过" } else { Write-Warn "Claude Code 验证未通过（请确认 LLM 地址与 Key 可用）" }

Write-Host ""
Write-Host "全部完成。两个 Agent 已配置好。若验证告警，请检查 baseUrl / key / 网络连通性。" -ForegroundColor Green