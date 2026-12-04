
from getpass import getpass

from campus_login.client import login
from campus_login.credentials import (
    load_credentials,
    save_credentials,
)


def main() -> None:
    credentials = load_credentials()

    if credentials is None:
        # TODO 1：手动输入账号和密码
        username = input("请输入账号:")
        password = getpass("请输入密码:")
    else:
        # TODO 2：解包账号和密码
        # 提示已读取本地凭据
        username,password = credentials
    

    # TODO 3：调用 login 函数
    # 如果登录成功，并且之前没有保存凭据
    # 则调用 save_credentials 保存凭据
    if login(username,password) :
        if credentials is None:
          save_credentials(username,password)
        print("校园网登录成功！")
    # TODO 4：显示登录结果
    else:
        print("登录失败！")
