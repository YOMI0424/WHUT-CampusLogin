
import requests

import requests

from campus_login.config import (
    LOGIN_URL,
    CSRF_URL,
    TIMEOUT,
    NAS_ID,
)


def get_csrf_token(session: requests.Session) -> str:
    response = session.get(
        CSRF_URL,
        timeout=TIMEOUT,
    )

    response.raise_for_status()

    return response.json()["csrf_token"]


def login(username: str, password: str) -> bool:
    payload = {
        "username": username,
        "password": password,
        "switchip": "",
        "nasId": NAS_ID,
        "userIpv4": "",
        "userMac": "",
        "captcha": "",
        "captchaId": "",
    }

    with requests.Session() as session:
        print("正在获取 CSRF Token...")

        csrf_token = get_csrf_token(session)

        print("已获取 CSRF Token")
        print("当前 Cookie 数量：", len(session.cookies))

        headers = {
            "X-CSRF-Token": csrf_token,
        }

        print("正在发送登录请求...")

        response = session.post(
            LOGIN_URL,
            data=payload,
            headers=headers,
            timeout=TIMEOUT,
        )

        print("HTTP 状态码：", response.status_code)

        if response.status_code == 400:
            result = response.json()
            print("错误信息：", result.get("error"))

        response.raise_for_status()

        result = response.json()

        print("业务状态码：", result.get("code"))
        print("认证信息：", result.get("authMsg"))

        return result.get("code") == 0
