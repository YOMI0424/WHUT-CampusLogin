import requests
import logging
from campus_login.exceptions import ProtocolError

from campus_login.config import (
    CSRF_URL,
    LOGIN_URL,
    NAS_ID,
    TIMEOUT,
)

logger = logging.getLogger(__name__)

def get_csrf_token(session: requests.Session) -> str:
    response = session.get(
        CSRF_URL,
        timeout=TIMEOUT,
    )

    response.raise_for_status()

    result = response.json()

    if not isinstance(result, dict):
        raise ProtocolError("Token 响应格式错误")

    token = result.get("csrf_token")

    if not isinstance(token, str) or not token:
        raise ProtocolError("服务器未返回有效的 CSRF Token")
    
    return token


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
        logger.info("开始执行校园网认证")
        csrf_token = get_csrf_token(session)

        logger.debug("获取CSRF Token成功")
        logger.debug("当前 Cookie 数量：%d", len(session.cookies))

        headers = {
            "X-CSRF-Token": csrf_token,
        }

        logger.info("正在发送登录请求")

        response = session.post(
            LOGIN_URL,
            data=payload,
            headers=headers,
            timeout=TIMEOUT,
        )

        logger.info("HTTP 状态码：%d", response.status_code)

        response.raise_for_status()

        result = response.json()

        if not isinstance(result, dict) or "code" not in result:
            raise ProtocolError("登录响应格式错误")

        return result.get("code") == 0
