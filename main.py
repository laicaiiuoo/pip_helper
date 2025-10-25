import os
import sys
import subprocess
import shlex
#函数这一块
def run_cmd(command: str):
    full_cmd = f'"{sys.executable}" -m {command}'
    process = subprocess.Popen(full_cmd, shell=True,
                               stdout=subprocess.PIPE,
                               stderr=subprocess.STDOUT,
                               text=True)
    for line in iter(process.stdout.readline, ''):
        print(line, end='')
    process.wait()
    return process.returncode

def pause():
    input("\n按回车键继续...")

#功能这一块
def set_pip_source():
    print("\n=== 设置 pip 镜像源 ===")
    mirrors = {
        "1": ("阿里云", "https://mirrors.aliyun.com/pypi/simple", "mirrors.aliyun.com"),
        "2": ("清华大学", "https://pypi.tuna.tsinghua.edu.cn/simple", "pypi.tuna.tsinghua.edu.cn"),
        "3": ("腾讯云", "http://mirrors.cloud.tencent.com/pypi/simple", "mirrors.cloud.tencent.com"),
        "4": ("自定义", None, None)
    }
    for k, v in mirrors.items():
        print(f"{k}. {v[0]}")
    choice = input("请选择（1-4）：").strip()
    if choice not in mirrors:
        print("无效选择！")
        return
    if choice == "4":
        url = input("请输入自定义镜像 URL（如 https://example.com/simple）：").strip()
        host = url.split("//")[-1].split("/")[0]
    else:
        url = mirrors[choice][1]
        host = mirrors[choice][2]
    print(f"\n正在设置镜像源为：{url}")
    run_cmd(f'pip config set global.index-url {url}')
    run_cmd(f'pip config set install.trusted-host {host}')
    print("镜像源配置完成。")
    pause()

def install_packages():
    print("\n=== 安装第三方模块 ===")
    pkgs = input("请输入要安装的包名（空格分隔，可一次多个）：").strip()
    if not pkgs:
        print("未输入任何包名。")
        return
    cmd = f'pip install {pkgs}'
    print(f"\n执行：{cmd}")
    run_cmd(cmd)
    pause()

def uninstall_packages():
    print("\n=== 卸载第三方模块 ===")
    pkgs = input("请输入要卸载的包名（空格分隔，可一次多个）：").strip()
    if not pkgs:
        print("未输入任何包名。")
        return
    cmd = f'pip uninstall -y {pkgs}'
    print(f"\n执行：{cmd}")
    run_cmd(cmd)
    pause()

def list_installed():
    print("\n=== 已安装的第三方模块 ===")
    run_cmd('pip list')
    pause()

def upgrade_pip():
    print("\n=== 升级 pip ===")
    run_cmd('pip install --upgrade pip')
    pause()
#主界面这一块
def main_menu():
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print("=" * 40)
        print(" pip 管理工具（Python {})".format(sys.version.split()[0]))
        print("=" * 40)
        print("1. 设置 pip 下载源")
        print("2. 安装第三方模块")
        print("3. 卸载第三方模块")
        print("4. 查看已安装的模块")
        print("5. 升级 pip")
        print("0. 退出")
        choice = input("\n请选择操作编号：").strip()
        if choice == "1":
            set_pip_source()
        elif choice == "2":
            install_packages()
        elif choice == "3":
            uninstall_packages()
        elif choice == "4":
            list_installed()
        elif choice == "5":
            upgrade_pip()
        elif choice == "0":
            print("Bye!")
            break
        else:
            print("无效输入，请重新选择。")
            pause()

if __name__ == '__main__':
    try:
        main_menu()
    except KeyboardInterrupt:
        print("\n已手动中断。")
    finally:
        pause()
