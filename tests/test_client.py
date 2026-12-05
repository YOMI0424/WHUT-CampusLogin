from unittest.mock import Mock
import requests
import pytest
from campus_login.client import get_csrf_token
from campus_login.config import CSRF_URL,TIMEOUT
from campus_login.exceptions import ProtocolError

def test_get_csrf_token_success():
    response = Mock(spec = requests.Response)
    response.json.return_value = {
        "csrf_token": "test-token"
    }

    session = Mock(spec = requests.Session)
    session.get.return_value = response

    token = get_csrf_token(session)

    assert token == "test-token"

    session.get.assert_called_once_with(
        CSRF_URL,
        timeout = TIMEOUT
    )

    response.raise_for_status.assert_called_once()

def test_get_csrf_token_missing():
    response = Mock(spec = requests.Response)
    response.json.return_value = {}
   
    session = Mock(spec = requests.Session)
    session.get.return_value = response

    with pytest.raises(ProtocolError):
        get_csrf_token(session)

def test_get_csrf_token_empty():
    response = Mock(spec = requests.Response)
    response.json.return_value = {
        "csrf_token": ""
    }
   
    session = Mock(spec = requests.Session)
    session.get.return_value = response

    with pytest.raises(ProtocolError):
        get_csrf_token(session)

    
def test_get_csrf_token_invalid_type():
    response = Mock(spec = requests.Response)
    response.json.return_value = {
        "csrf_token": 1
    }
   
    session = Mock(spec = requests.Session)
    session.get.return_value = response

    with pytest.raises(ProtocolError):
        get_csrf_token(session)

def test_get_csrf_token_invalid_response():
    response = Mock(spec = requests.Response)
    response.json.return_value = []
   
    session = Mock(spec = requests.Session)
    session.get.return_value = response

    with pytest.raises(ProtocolError):
        get_csrf_token(session)


def test_get_csrf_token_timeout():
    # Arrange：准备模拟对象
    session = Mock(spec=requests.Session)

    session.get.side_effect = requests.exceptions.Timeout(
        "模拟网络超时"
    )

    # Act & Assert：执行真实业务函数并检查异常
    with pytest.raises(requests.exceptions.Timeout):
        get_csrf_token(session)

    session.get.assert_called_once_with(
        CSRF_URL,
        timeout=TIMEOUT,
    )