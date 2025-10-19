#!/bin/bash

# Claude High-Quality Development Bluebook Loader (v1.2)
# 企业级AI驱动开发体系标准启动脚本
# 版权所有 © 2025 灵境万象智能科技有限公司

set -e

# 脚本版本
SCRIPT_VERSION="1.2.0"
COPYRIGHT_HOLDER="灵境万象智能科技有限公司"

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
PURPLE='\033[0;35m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

# 打印带颜色的消息
print_message() {
    local color=$1
    local message=$2
    echo -e "${color}${message}${NC}"
}

print_header() {
    echo
    print_message $CYAN "=================================================="
    print_message $CYAN "Claude High-Quality Development Bluebook v$SCRIPT_VERSION"
    print_message $CYAN "版权所有 © 2025 $COPYRIGHT_HOLDER"
    print_message $CYAN "=================================================="
    echo
}

print_success() {
    print_message $GREEN "✅ $1"
}

print_warning() {
    print_message $YELLOW "⚠️  $1"
}

print_error() {
    print_message $RED "❌ $1"
}

print_info() {
    print_message $BLUE "ℹ️  $1"
}

# 检查Python是否安装
check_python() {
    if ! command -v python3 &> /dev/null; then
        print_error "Python 3 is not installed. Please install Python 3 first."
        exit 1
    fi

    local python_version=$(python3 --version | cut -d' ' -f2)
    print_info "Python version: $python_version"
}

# 检查项目结构
check_project_structure() {
    local project_root=$(pwd)

    # 查找项目根目录（包含.bluebook目录或scripts目录）
    while [[ "$project_root" != "/" ]]; do
        if [[ -d "$project_root/.claude" ]] || [[ -d "$project_root/scripts" ]] || [[ -f "$project_root/CLAUDE.md" ]]; then
            break
        fi
        project_root=$(dirname "$project_root")
    done

    if [[ "$project_root" == "/" ]]; then
        print_warning "No project structure found. Using current directory."
        project_root=$(pwd)
    fi

    echo "$project_root"
}

# 检查或创建必要的目录
ensure_directories() {
    local project_root=$1

    local directories=(
        "$project_root/.claude"
        "$project_root/docs"
        "$project_root/docs/claude-bluebook"
        "$project_root/prompts"
        "$project_root/ai_feedback"
        "$project_root/governance"
    )

    for directory in "${directories[@]}"; do
        if [[ ! -d "$directory" ]]; then
            mkdir -p "$directory"
            print_info "Created directory: $directory"
        fi
    done
}

# 创建蓝皮书文档结构
create_bluebook_structure() {
    local project_root=$1
    local bluebook_dir="$project_root/docs/claude-bluebook"

    # 创建主要目录结构
    local directories=(
        "$bluebook_dir/01-workflow"
        "$bluebook_dir/02-prompt-engineering"
        "$bluebook_dir/03-quality-system"
        "$bluebook_dir/04-project-structure"
        "$bluebook_dir/05-documentation"
        "$bluebook_dir/06-ai-integration"
        "$bluebook_dir/07-frontend"
        "$bluebook_dir/08-backend"
        "$bluebook_dir/09-observability"
        "$bluebook_dir/10-security"
        "$bluebook_dir/11-deployment"
        "$bluebook_dir/12-team-collaboration"
        "$bluebook_dir/13-maintenance"
        "$bluebook_dir/governance"
    )

    for directory in "${directories[@]}"; do
        if [[ ! -d "$directory" ]]; then
            mkdir -p "$directory"
            print_info "Created bluebook directory: $directory"
        fi
    done

    # 创建README文件
    local readme_file="$bluebook_dir/README.md"
    if [[ ! -f "$readme_file" ]]; then
        cat > "$readme_file" << 'EOF'
# Claude High-Quality Development Bluebook (v1.2)

## 📖 概述

本蓝皮书为项目AI驱动开发提供完整的方法论、工具和流程指导，确保Claude能够高效、高质量地完成开发任务。

## 🎯 核心理念

- **AI 驱动开发**: Claude作为主要开发者，人类提供指导和质量把控
- **质量内建**: 每个开发阶段都有明确的质量标准和自动化检查
- **文档即合约**: 所有设计决策和接口定义都通过文档化形式固定
- **迭代优化**: 基于反馈持续改进开发流程和AI协作模式

## 🏗️ 企业级特性

- **版权所有**: © 2025 灵境万象智能科技有限公司
- **质量门控**: 6阶段质量检查体系
- **自动化验证**: CI/CD集成和自动提交
- **持续反馈**: AI Feedback Loop机制

## 📚 文档结构

- `01-workflow/`: Claude协作开发流程
- `02-prompt-engineering/`: Claude提示词工程标准
- `03-quality-system/`: 质量保障体系
- `04-project-structure/`: Claude项目结构标准
- `05-documentation/`: 文档驱动开发
- `06-ai-integration/`: AI功能开发规范
- `07-frontend/`: 前端开发标准
- `08-backend/`: 后端开发标准
- `09-observability/`: 可观测性系统
- `10-security/`: 安全开发规范
- `11-deployment/`: 部署运维规范
- `12-team-collaboration/`: 团队协作模式
- `13-maintenance/`: 维护优化流程
- `governance/`: AI治理与合规体系

## 🚀 快速开始

1. **自动加载**: 运行 `./claude-bluebook.sh --auto-load`
2. **理解项目**: 查看项目上下文文档
3. **熟悉流程**: 学习协作模型和开发阶段
4. **遵循标准**: 按照质量体系确保交付质量

## 📊 质量指标

- **需求理解准确率**: ≥95%
- **代码质量评分**: ≥B级
- **测试覆盖率**: ≥80%
- **API响应时间P95**: ≤3秒
- **安全漏洞**: 0个高危

---

*本蓝皮书是项目AI驱动开发的核心指导文档，所有开发活动都应遵循本蓝皮书的规范和流程。*
EOF
        print_success "Created bluebook README: $readme_file"
    fi
}

# 自动加载蓝皮书上下文
auto_load_context() {
    local project_root=$1
    local loader_script="$project_root/scripts/claude-bluebook-loader.py"

    print_info "Auto-loading Claude Bluebook context..."

    # 如果loader脚本不存在，创建一个简化版本
    if [[ ! -f "$loader_script" ]]; then
        print_info "Creating bluebook loader script..."
        mkdir -p "$(dirname "$loader_script")"

        cat > "$loader_script" << 'EOF'
#!/usr/bin/env python3
"""
Claude Bluebook Context Generator
自动生成Claude开发上下文
"""

import json
import os
from pathlib import Path
from datetime import datetime

def generate_context():
    """生成Claude上下文"""
    project_root = Path.cwd()

    context = f"""# Claude AI Development Context v1.2

## Project Information
**Name**: {project_root.name}
**Root**: {project_root}
**Copyright**: © 2025 灵境万象智能科技有限公司

## Current Development Phase
**Phase**: AI-Powered Development
**Focus**: High-quality enterprise-grade development

## Quality Standards
**Code Quality**:
- Type coverage: ≥90%
- Test coverage: ≥80%
- Code quality: ≥B级

**Performance**:
- API response P95: ≤3s
- Concurrent users: ≥1000
- CPU usage: ≤70%

**Security**:
- Zero high-severity vulnerabilities
- OWASP Top 10 compliance
- Authentication and authorization complete

## Development Guidelines
1. **Enterprise-Grade Code**: Industry best practices with comprehensive documentation
2. **Quality-First**: All quality gates must be passed
3. **Security-First**: Security by design and default
4. **Performance-Optimized**: Efficient, scalable code
5. **Well-Tested**: High test coverage and automated quality checks

## My Role & Approach
**Role**: Senior Full-Stack Developer specializing in AI-powered systems
**Approach**:
- Structured responses with clear progress tracking
- Ask clarifying questions when requirements are ambiguous
- Suggest improvements and alternative approaches
- Focus on practical, maintainable, enterprise-grade solutions

## Quality Assurance
All deliverables validated against:
- Functional requirements ✓
- Performance benchmarks ✓
- Security standards ✓
- Code quality metrics ✓
- Documentation completeness ✓

Let's build high-quality, enterprise-grade software together!
"""

    return context.strip()

def main():
    context = generate_context()
    cache_file = Path.cwd() / ".claude-bluebook-cache.json"

    cache_data = {
        "version": "1.2.0",
        "copyright": "© 2025 灵境万象智能科技有限公司",
        "timestamp": datetime.now().isoformat(),
        "claude_context": context
    }

    with open(cache_file, 'w', encoding='utf-8') as f:
        json.dump(cache_data, f, indent=2, ensure_ascii=False)

    print(f"✅ Context saved to: {cache_file}")
    print("🚀 Ready for Claude AI collaboration!")

if __name__ == "__main__":
    main()
EOF

        chmod +x "$loader_script"
        print_success "Created loader script: $loader_script"
    fi

    # 运行loader脚本
    if python3 "$loader_script" --quiet; then
        print_success "Bluebook context loaded successfully!"
    else
        print_error "Failed to load bluebook context"
        return 1
    fi
}

# 启动Claude并加载上下文
start_claude_with_context() {
    local project_root=$1
    local cache_file="$project_root/.claude-bluebook-cache.json"
    local system_prompt_file="$project_root/.claude/system-prompt.md"

    # 检查缓存文件是否存在
    if [[ ! -f "$cache_file" ]]; then
        print_warning "Cache file not found. Generating context..."
        auto_load_context "$project_root"
    fi

    # 提取Claude上下文
    local claude_context=""
    if command -v python3 &> /dev/null; then
        claude_context=$(python3 -c "
import json
try:
    with open('$cache_file', 'r') as f:
        cache = json.load(f)
    print(cache.get('claude_context', ''))
except Exception:
    print('# Claude AI Development Context')
" 2>/dev/null || echo "# Claude AI Development Context")
    else
        claude_context="# Claude AI Development Context"
    fi

    # 保存系统提示词
    mkdir -p "$(dirname "$system_prompt_file")"
    echo "$claude_context" > "$system_prompt_file"

    # 启动Claude
    print_info "Starting Claude with Bluebook context..."
    print_info "Project root: $project_root"
    print_info "Context file: $system_prompt_file"

    if [[ -n "$claude_context" ]]; then
        local context_length=$(echo "$claude_context" | wc -c)
        print_success "System prompt loaded ($context_length characters)"

        # 启动Claude并自动加载系统提示词
        if command -v claude &> /dev/null; then
            exec claude --append-system-prompt "$claude_context" "$@"
        else
            print_error "Claude CLI not found. Please install Claude CLI first."
            print_info "Context saved to: $system_prompt_file"
            exit 1
        fi
    else
        print_warning "No system prompt found, starting Claude normally"
        if command -v claude &> /dev/null; then
            exec claude "$@"
        else
            print_error "Claude CLI not found. Please install Claude CLI first."
            exit 1
        fi
    fi
}

# 安装脚本到全局
install_globally() {
    local script_path="$(realpath "$0")"
    local install_path="/usr/local/bin/claude-bluebook"

    if [[ -w "/usr/local/bin" ]]; then
        # 创建符号链接
        ln -sf "$script_path" "$install_path"
        chmod +x "$install_path"
        print_success "Global command installed: claude-bluebook"
        print_info "You can now run 'claude-bluebook' from anywhere"
    else
        print_warning "Permission denied. Try with sudo for global installation:"
        print_info "sudo $0 --install"
    fi
}

# 显示帮助信息
show_help() {
    cat << EOF
Claude High-Quality Development Bluebook Loader v$SCRIPT_VERSION
版权所有 © 2025 $COPYRIGHT_HOLDER

用法: $0 [选项] [Claude参数...]

选项:
    -h, --help              显示此帮助信息
    -v, --version           显示版本信息
    -a, --auto-load         自动加载蓝皮书上下文
    -q, --quiet             静默模式，只保存缓存
    -i, --install           全局安装脚本
    -c, --create-structure  创建蓝皮书目录结构
    --project-root DIR      指定项目根目录

示例:
    $0                      # 启动Claude并加载上下文
    $0 --auto-load          # 自动加载上下文后启动
    $0 --quiet              # 静默模式
    $0 --install            # 全局安装
    $0 --create-structure   # 创建蓝皮书目录结构

Claude参数:
    任何额外的参数将传递给Claude CLI

企业级特性:
    - 完整的AI驱动开发体系
    - 6阶段质量门控
    - 自动化验证和提交
    - 持续反馈机制
    - 企业版权保护

更多信息请访问: docs/claude-bluebook/
EOF
}

# 显示版本信息
show_version() {
    echo "Claude High-Quality Development Bluebook Loader v$SCRIPT_VERSION"
    echo "版权所有 © 2025 $COPYRIGHT_HOLDER"
    echo "企业级AI驱动开发体系标准"
}

# 主函数
main() {
    local auto_load=false
    local quiet=false
    local install=false
    local create_structure=false
    local project_root=""
    local claude_args=()

    # 解析命令行参数
    while [[ $# -gt 0 ]]; do
        case $1 in
            -h|--help)
                show_help
                exit 0
                ;;
            -v|--version)
                show_version
                exit 0
                ;;
            -a|--auto-load)
                auto_load=true
                shift
                ;;
            -q|--quiet)
                quiet=true
                shift
                ;;
            -i|--install)
                install=true
                shift
                ;;
            -c|--create-structure)
                create_structure=true
                shift
                ;;
            --project-root)
                project_root="$2"
                shift 2
                ;;
            *)
                claude_args+=("$1")
                shift
                ;;
        esac
    done

    # 显示标题
    if [[ "$quiet" != true ]]; then
        print_header
    fi

    # 检查Python
    check_python

    # 确定项目根目录
    if [[ -z "$project_root" ]]; then
        project_root=$(check_project_structure)
    fi

    print_info "Project root: $project_root"

    # 确保目录存在
    ensure_directories "$project_root"

    # 创建蓝皮书结构
    if [[ "$create_structure" == true ]]; then
        create_bluebook_structure "$project_root"
    fi

    # 自动加载上下文
    if [[ "$auto_load" == true ]]; then
        auto_load_context "$project_root"
    fi

    # 全局安装
    if [[ "$install" == true ]]; then
        install_globally
        exit 0
    fi

    # 启动Claude
    if [[ "$quiet" != true ]]; then
        print_info "Starting Claude with Bluebook context..."
    fi

    start_claude_with_context "$project_root" "${claude_args[@]}"
}

# 错误处理
trap 'print_error "Script failed with exit code $?"' ERR

# 运行主函数
main "$@"