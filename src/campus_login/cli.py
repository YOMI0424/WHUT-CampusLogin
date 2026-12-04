
from getpass import getpass

from campus_login.client import login
from campus_login.credentials import (
    load_credentials,
    save_credentials,
)


def main() -> None:
    credentials = load_credentials()

    if credentials is None:
        username = input("请输入账号：")
        password = getpass("请输入密码：")
    else:
        username, password = credentials
        print("已读取本地凭据")

    if login(username, password):
        if credentials is None:
            save_credentials(username, password)
            print("凭据已保存")

        print("校园网登录成功！")
    else:
        print("校园网登录失败！")
