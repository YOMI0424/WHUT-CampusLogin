
import argparse
from getpass import getpass

from campus_login.client import login
from campus_login.credentials import (
    load_credentials,
    save_credentials,
    clear_credentials,
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="CampusLogin 校园网自动登录工具"
    )

    group = parser.add_mutually_exclusive_group()

    group.add_argument(
        "--configure",
        action="store_true",
        help="重新配置校园网账号密码",
    )

    group.add_argument(
        "--clear",
        action="store_true",
        help="删除本地保存的凭据",
    )

    return parser.parse_args()


def main() -> None:
    args = parse_args()

    # TODO 1：如果 args.clear 为 True
    # 删除凭据、显示结果，然后结束 main 函数
    if args.clear is True:
        if clear_credentials():
            print("已删除账号密码")
        else:
            print("没有已保存的凭据")
        return None
    credentials = load_credentials()

    # TODO 2：如果 args.configure 为 True
    # 或者 credentials 为 None
    # 手动输入账号密码
    # 否则读取已有凭据
    need_input = args.configure is True or credentials is None
    if need_input:
        username = input("请输入账号: ")
        password = getpass("请输入密码: ")
    else:
        assert credentials is not None
        username, password = credentials
    # TODO 3：调用 login 函数
    # 登录成功后，如果使用的是新输入的凭据
    # 则保存凭据
    if login(username,password):
        if need_input:
            save_credentials(username, password)
    # TODO 4：显示登录结果
        print("登录成功！")
    else:
        print("登录失败！")

