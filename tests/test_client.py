from unittest.mock import MagicMock, Mock

import pytest
import requests

from campus_login import client
from campus_login.client import get_csrf_token
from campus_login.config import CSRF_URL, TIMEOUT
from campus_login.exceptions import ProtocolError


def test_get_csrf_token_success():
    response = Mock(spec=requests.Response)
    response.json.return_value = {"csrf_token": "test-token"}

    session = Mock(spec=requests.Session)
    session.get.return_value = response

    token = get_csrf_token(session)

    assert token == "test-token"

    session.get.assert_called_once_with(CSRF_URL, timeout=TIMEOUT)

    response.raise_for_status.assert_called_once()


# 参数化测试
@pytest.mark.parametrize(
    "response_data",
    [
        {},
        {"csrf_token": ""},
        {"csrf_token": 1},
        [],
    ],
    ids=[
        "missing",
        "empty",
        "invalid-type",
        "invalid-response",
    ],
)
def test_get_csrf_token_invalid(response_data):
    response = Mock(spec=requests.Response)
    response.json.return_value = response_data

    session = Mock(spec=requests.Session)
    session.get.return_value = response

    with pytest.raises(ProtocolError):
        get_csrf_token(session)


def test_get_csrf_token_timeout():
    # Arrange：准备模拟对象
    session = Mock(spec=requests.Session)

    session.get.side_effect = requests.exceptions.Timeout("模拟网络超时")

    # Act & Assert：执行真实业务函数并检查异常
    with pytest.raises(requests.exceptions.Timeout):
        get_csrf_token(session)

    session.get.assert_called_once_with(
        CSRF_URL,
        timeout=TIMEOUT,
    )


def test_login_success(monkeypatch):
    response = Mock(spec=requests.Response)
    response.status_code = 200
    response.json.return_value = {"code": 0}

    session = MagicMock()
    session.__enter__.return_value = session
    session.post.return_value = response

    mock_session = Mock(return_value=session)

    monkeypatch.setattr(
        client.requests,
        "Session",
        mock_session,
    )

    mock_get_token = Mock(return_value="test-token")

    monkeypatch.setattr(
        client,
        "get_csrf_token",
        mock_get_token,
    )

    assert client.login("test_user", "test_password") is True

    mock_get_token.assert_called_once_with(session)

    session.post.assert_called_once()

    response.raise_for_status.assert_called_once()


def test_login_failure(monkeypatch):
    response = Mock(spec=requests.Response)
    response.status_code = 200
    response.json.return_value = {"code": 1}

    session = MagicMock()
    session.__enter__.return_value = session
    session.post.return_value = response

    mock_session = Mock(return_value=session)

    monkeypatch.setattr(
        client.requests,
        "Session",
        mock_session,
    )

    mock_get_token = Mock(return_value="test-token")

    monkeypatch.setattr(
        client,
        "get_csrf_token",
        mock_get_token,
    )

    assert client.login("test_user", "test_password") is False

    mock_get_token.assert_called_once_with(session)

    session.post.assert_called_once()

    response.raise_for_status.assert_called_once()
