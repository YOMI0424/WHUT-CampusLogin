from getpass import getpass

from campus_login.client import login


def main() -> None:
    username = input("请输入校园网账号：")
    password = getpass("请输入校园网密码：")

    if login(username, password):
        print("校园网登录成功！")
    else:
        print("校园网登录失败！")