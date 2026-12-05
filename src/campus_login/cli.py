import requests
import argparse
import logging
from keyring.errors import KeyringError
from campus_login.exceptions import ProtocolError
from getpass import getpass
from campus_login.log_config import setup_logging

from campus_login.client import login
from campus_login.credentials import (
    load_credentials,
    save_credentials,
    clear_credentials,
)

logger = logging.getLogger(__name__)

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


def run() -> None:
    args = parse_args()

    #  1：如果 args.clear 为 True
    # 删除凭据、显示结果，然后结束 run 函数
    if args.clear is True:
        if clear_credentials():
            print("已删除账号密码")
        else:
            print("没有已保存的凭据")
        return None
    credentials = load_credentials()

    #  2：如果 args.configure 为 True
    # 或者 credentials 为 None
    # 手动输入账号密码
    # 否则读取已有凭据
    need_input = args.configure is True or credentials is None
    if need_input:
        username = input("请输入账号: ")
        password = getpass("请输入密码: ")
    else:
        assert credentials is not None
        logger.info("成功读取本地凭据")
        username, password = credentials
    #  3：调用 login 函数
    # 登录成功后，如果使用的是新输入的凭据
    # 则保存凭据
    if login(username,password):
        if need_input:
            try:
                save_credentials(username, password)
            except KeyringError:
                print("本地凭据保存失败，下次需要重新输入")
                logger.warning("本地凭据保存失败")
            else:
                print("本地凭据已保存")
    #  4：显示登录结果
        print("登录成功！")
        logger.info("校园网登录成功!")
    else:
        print("登录失败！")
        logger.warning("校园网登录失败!")


def main() -> None:
    try:
        setup_logging()
    except OSError:
        print("无法创建日志文件，将继续执行登录")
    logger.info("CampusLogin 启动")
    try:
        run()

    except requests.exceptions.Timeout:
        logger.error("校园网请求超时")
        print("请求超时，请检查校园网连接")

    except requests.exceptions.ConnectionError:
        logger.error("网络连接异常")
        print("无法连接校园网服务器")

    except requests.exceptions.HTTPError as e:
        assert e.response is not None
        status = e.response.status_code
        logger.error("HTTP 请求失败，状态码：%s", status)
        print(f"HTTP 请求失败，状态码：{status}")

    except requests.exceptions.JSONDecodeError:
        logger.error("服务器返回了无效的 JSON 数据")
        print("服务器返回了无效的 JSON 数据")

    except requests.exceptions.RequestException:
        logger.error("网络请求发生异常")
        print("网络请求发生异常")

    except ProtocolError as e:
        logger.error("服务器协议异常：%s", e)
        print(f"服务器协议异常：{e}")

    except KeyringError:
        logger.error("本地凭据管理发生异常")
        print("本地凭据管理发生异常")

    except KeyboardInterrupt:
        print("\n用户取消操作")
        logger.info("用户主动取消操作")
