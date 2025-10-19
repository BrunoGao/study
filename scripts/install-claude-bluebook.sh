#!/bin/bash

# Claude Bluebook Global Installation Script
# 全局安装Claude蓝皮书工具
# 版权所有 © 2025 灵境万象智能科技有限公司

set -e

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
PURPLE='\033[0;35m'
CYAN='\033[0;36m'
NC='\033[0m'

# 版本信息
VERSION="1.2.0"
COPYRIGHT_HOLDER="灵境万象智能科技有限公司"

# 打印带颜色的消息
print_message() {
    local color=$1
    local message=$2
    echo -e "${color}${message}${NC}"
}

print_header() {
    echo
    print_message $CYAN "=================================================="
    print_message $CYAN "Claude Bluebook Global Installer v$VERSION"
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

# 检查是否为root用户
check_root() {
    if [[ $EUID -eq 0 ]]; then
        print_warning "Running as root user"
        return 0
    else
        print_info "Running as regular user"
        return 1
    fi
}

# 检查系统类型
detect_system() {
    if [[ "$OSTYPE" == "linux-gnu"* ]]; then
        echo "linux"
    elif [[ "$OSTYPE" == "darwin"* ]]; then
        echo "macos"
    elif [[ "$OSTYPE" == "msys" ]] || [[ "$OSTYPE" == "cygwin" ]]; then
        echo "windows"
    else
        echo "unknown"
    fi
}

# 检查命令是否存在
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# 安装到用户本地目录
install_user_local() {
    local install_dir="$HOME/.local/bin"
    local script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
    local project_root="$(dirname "$script_dir")"

    print_info "Installing to user local directory: $install_dir"

    # 创建用户本地bin目录
    mkdir -p "$install_dir"

    # 创建主脚本符号链接
    local main_script="$project_root/claude-bluebook.sh"
    local install_script="$install_dir/claude-bluebook"

    if [[ -f "$main_script" ]]; then
        ln -sf "$main_script" "$install_script"
        chmod +x "$install_script"
        print_success "Installed claude-bluebook command to $install_script"
    else
        print_error "Main script not found: $main_script"
        return 1
    fi

    # 创建辅助脚本符号链接
    local loader_script="$script_dir/claude-bluebook-loader.py"
    local install_loader="$install_dir/claude-bluebook-loader"

    if [[ -f "$loader_script" ]]; then
        ln -sf "$loader_script" "$install_loader"
        chmod +x "$install_loader"
        print_success "Installed claude-bluebook-loader command to $install_loader"
    fi

    # 检查PATH
    if [[ ":$PATH:" != *":$install_dir:"* ]]; then
        print_warning "Please add $install_dir to your PATH:"
        print_info "echo 'export PATH=\"\$PATH:$install_dir\"' >> ~/.bashrc"
        print_info "echo 'export PATH=\"\$PATH:$install_dir\"' >> ~/.zshrc"
        print_info "source ~/.bashrc  # or source ~/.zshrc"
    else
        print_success "Installation directory is already in PATH"
    fi

    return 0
}

# 安装到系统全局目录
install_system_global() {
    local install_dir="/usr/local/bin"
    local script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
    local project_root="$(dirname "$script_dir")"

    print_info "Installing to system global directory: $install_dir"

    # 检查权限
    if [[ ! -w "$install_dir" ]]; then
        print_error "Permission denied. Cannot write to $install_dir"
        print_info "Try running with sudo:"
        print_info "sudo $0"
        return 1
    fi

    # 创建主脚本符号链接
    local main_script="$project_root/claude-bluebook.sh"
    local install_script="$install_dir/claude-bluebook"

    if [[ -f "$main_script" ]]; then
        ln -sf "$main_script" "$install_script"
        chmod +x "$install_script"
        print_success "Installed claude-bluebook command to $install_script"
    else
        print_error "Main script not found: $main_script"
        return 1
    fi

    # 创建辅助脚本符号链接
    local loader_script="$script_dir/claude-bluebook-loader.py"
    local install_loader="$install_dir/claude-bluebook-loader"

    if [[ -f "$loader_script" ]]; then
        ln -sf "$loader_script" "$install_loader"
        chmod +x "$install_loader"
        print_success "Installed claude-bluebook-loader command to $install_loader"
    fi

    return 0
}

# 验证安装
verify_installation() {
    print_info "Verifying installation..."

    # 检查主命令
    if command_exists claude-bluebook; then
        print_success "claude-bluebook command is available"
        print_info "Version: $(claude-bluebook --version 2>/dev/null || echo 'Unknown')"
    else
        print_warning "claude-bluebook command not found in PATH"
    fi

    # 检查加载器命令
    if command_exists claude-bluebook-loader; then
        print_success "claude-bluebook-loader command is available"
    else
        print_warning "claude-bluebook-loader command not found in PATH"
    fi

    # 检查依赖
    if command_exists python3; then
        local python_version=$(python3 --version 2>&1 | cut -d' ' -f2)
        print_success "Python 3 is available: $python_version"
    else
        print_error "Python 3 is not installed"
        print_info "Please install Python 3 to use the bluebook loader"
    fi

    if command_exists claude; then
        print_success "Claude CLI is available"
    else
        print_warning "Claude CLI is not installed"
        print_info "Please install Claude CLI to use with bluebook"
    fi
}

# 创建桌面快捷方式（Linux）
create_desktop_entry() {
    local desktop_dir="$HOME/.local/share/applications"
    local desktop_file="$desktop_dir/claude-bluebook.desktop"

    if [[ ! -d "$desktop_dir" ]]; then
        mkdir -p "$desktop_dir"
    fi

    cat > "$desktop_file" << EOF
[Desktop Entry]
Version=1.0
Type=Application
Name=Claude Bluebook
Comment=启动Claude并加载高质量开发蓝皮书
Exec=claude-bluebook
Icon=terminal
Terminal=true
Categories=Development;IDE;
EOF

    print_success "Created desktop entry: $desktop_file"
}

# 创建macOS应用
create_macos_app() {
    local app_dir="$HOME/Applications/Claude Bluebook.app"
    local contents_dir="$app_dir/Contents"
    local macos_dir="$contents_dir/MacOS"

    if [[ -d "$app_dir" ]]; then
        print_warning "macOS app already exists: $app_dir"
        return 0
    fi

    mkdir -p "$macos_dir"

    # 创建Info.plist
    cat > "$contents_dir/Info.plist" << EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>CFBundleDisplayName</key>
    <string>Claude Bluebook</string>
    <key>CFBundleExecutable</key>
    <string>claude-bluebook</string>
    <key>CFBundleIdentifier</key>
    <string>com.claude.bluebook</string>
    <key>CFBundleName</key>
    <string>Claude Bluebook</string>
    <key>CFBundleVersion</key>
    <string>$VERSION</string>
    <key>CFBundleShortVersionString</key>
    <string>$VERSION</string>
    <key>CFBundlePackageType</key>
    <string>APPL</string>
    <key>NSHighResolutionCapable</key>
    <true/>
</dict>
</plist>
EOF

    # 创建可执行文件
    cat > "$macos_dir/claude-bluebook" << 'EOF'
#!/bin/bash
exec claude-bluebook
EOF

    chmod +x "$macos_dir/claude-bluebook"

    print_success "Created macOS app: $app_dir"
}

# 卸载
uninstall() {
    print_info "Uninstalling Claude Bluebook..."

    local removed=false

    # 移除用户本地安装
    local user_bin="$HOME/.local/bin"
    if [[ -f "$user_bin/claude-bluebook" ]]; then
        rm -f "$user_bin/claude-bluebook"
        rm -f "$user_bin/claude-bluebook-loader"
        print_success "Removed from $user_bin"
        removed=true
    fi

    # 移除系统全局安装
    local system_bin="/usr/local/bin"
    if [[ -f "$system_bin/claude-bluebook" ]] || [[ -w "$system_bin" ]]; then
        rm -f "$system_bin/claude-bluebook"
        rm -f "$system_bin/claude-bluebook-loader"
        print_success "Removed from $system_bin"
        removed=true
    fi

    # 移除桌面快捷方式
    local desktop_file="$HOME/.local/share/applications/claude-bluebook.desktop"
    if [[ -f "$desktop_file" ]]; then
        rm -f "$desktop_file"
        print_success "Removed desktop entry"
        removed=true
    fi

    # 移除macOS应用
    local app_dir="$HOME/Applications/Claude Bluebook.app"
    if [[ -d "$app_dir" ]]; then
        rm -rf "$app_dir"
        print_success "Removed macOS app"
        removed=true
    fi

    if [[ "$removed" == true ]]; then
        print_success "Uninstallation completed"
    else
        print_warning "No installation found to uninstall"
    fi
}

# 显示帮助
show_help() {
    cat << EOF
Claude Bluebook Global Installer v$VERSION
版权所有 © 2025 $COPYRIGHT_HOLDER

用法: $0 [选项]

选项:
    -h, --help              显示此帮助信息
    -v, --version           显示版本信息
    -u, --user              安装到用户本地目录 (默认)
    -s, --system            安装到系统全局目录 (需要权限)
    --uninstall             卸载Claude Bluebook
    --verify                验证安装
    --create-desktop        创建桌面快捷方式 (Linux)
    --create-app            创建macOS应用

示例:
    $0                      # 安装到用户本地目录
    $0 --user              # 安装到用户本地目录
    $0 --system            # 安装到系统全局目录
    $0 --uninstall         # 卸载
    $0 --verify            # 验证安装
    $0 --create-desktop    # 创建桌面快捷方式

安装位置:
    - 用户本地: ~/.local/bin
    - 系统全局: /usr/local/bin

使用方法:
    安装后，您可以在任何位置运行:
    claude-bluebook --auto-load

更多信息请访问项目文档。
EOF
}

# 显示版本
show_version() {
    echo "Claude Bluebook Global Installer v$VERSION"
    echo "版权所有 © 2025 $COPYRIGHT_HOLDER"
    echo "企业级AI驱动开发体系标准"
}

# 主函数
main() {
    local install_type="user"
    local create_desktop=false
    local create_app=false
    local verify_only=false
    local uninstall_only=false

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
            -u|--user)
                install_type="user"
                shift
                ;;
            -s|--system)
                install_type="system"
                shift
                ;;
            --uninstall)
                uninstall_only=true
                shift
                ;;
            --verify)
                verify_only=true
                shift
                ;;
            --create-desktop)
                create_desktop=true
                shift
                ;;
            --create-app)
                create_app=true
                shift
                ;;
            *)
                print_error "Unknown option: $1"
                show_help
                exit 1
                ;;
        esac
    done

    # 显示标题
    print_header

    # 检测系统
    local system=$(detect_system)
    print_info "Detected system: $system"

    # 仅验证安装
    if [[ "$verify_only" == true ]]; then
        verify_installation
        exit 0
    fi

    # 仅卸载
    if [[ "$uninstall_only" == true ]]; then
        uninstall
        exit 0
    fi

    # 检查Python
    if ! command_exists python3; then
        print_error "Python 3 is not installed. Please install Python 3 first."
        exit 1
    fi

    # 执行安装
    local install_success=false

    case $install_type in
        "user")
            if install_user_local; then
                install_success=true
            fi
            ;;
        "system")
            if install_system_global; then
                install_success=true
            fi
            ;;
    esac

    if [[ "$install_success" == true ]]; then
        print_success "Installation completed successfully!"

        # 创建桌面快捷方式
        if [[ "$create_desktop" == true ]] && [[ "$system" == "linux" ]]; then
            create_desktop_entry
        fi

        # 创建macOS应用
        if [[ "$create_app" == true ]] && [[ "$system" == "macos" ]]; then
            create_macos_app
        fi

        # 验证安装
        verify_installation

        print_success "Claude Bluebook is now ready to use!"
        print_info "Run: claude-bluebook --auto-load"
    else
        print_error "Installation failed"
        exit 1
    fi
}

# 错误处理
trap 'print_error "Installation failed with exit code $?"' ERR

# 运行主函数
main "$@"