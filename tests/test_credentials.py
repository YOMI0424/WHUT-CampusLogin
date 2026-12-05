from unittest.mock import Mock

from campus_login import credentials
from campus_login.config import SERVICE_NAME


def test_save_credentials(monkeypatch):
    mock_set_password = Mock()

    monkeypatch.setattr(credentials.keyring, "set_password", mock_set_password)

    credentials.save_credentials("test_user", "test_password")

    mock_set_password.assert_called_once_with(
        SERVICE_NAME,
        "test_user",
        "test_password",
    )


def test_load_credentials_success(monkeypatch):
    mock_credential = Mock()
    mock_credential.username = "test_user"
    mock_credential.password = "test_password"

    mock_get_credential = Mock(return_value=mock_credential)

    monkeypatch.setattr(credentials.keyring, "get_credential", mock_get_credential)

    assert ("test_user", "test_password") == credentials.load_credentials()

    mock_get_credential.assert_called_once_with(SERVICE_NAME, None)


def test_load_credentials_missing(monkeypatch):
    mock_get_credential = Mock(return_value=None)

    monkeypatch.setattr(credentials.keyring, "get_credential", mock_get_credential)

    assert None == credentials.load_credentials()

    mock_get_credential.assert_called_once_with(SERVICE_NAME, None)


def test_clear_credentials_missing(monkeypatch):
    mock_load = Mock(return_value=None)
    mock_delete = Mock()

    monkeypatch.setattr(credentials, "load_credentials", mock_load)

    monkeypatch.setattr(credentials.keyring, "delete_password", mock_delete)

    result = credentials.clear_credentials()

    assert result is False

    mock_delete.assert_not_called()


def test_clear_credentials_success(monkeypatch):
    mock_load = Mock(return_value=("test_user", "test_password"))
    mock_delete = Mock()

    monkeypatch.setattr(credentials, "load_credentials", mock_load)

    monkeypatch.setattr(credentials.keyring, "delete_password", mock_delete)

    assert True == credentials.clear_credentials()

    mock_delete.assert_called_once_with(SERVICE_NAME, "test_user")
