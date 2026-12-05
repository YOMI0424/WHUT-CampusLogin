import argparse
from unittest.mock import Mock

from campus_login import cli


def test_first_login_success(monkeypatch, capsys):
    mock_args = Mock(
        return_value=argparse.Namespace(
            configure=False,
            clear=False,
        )
    )

    mock_load = Mock(return_value=None)
    mock_login = Mock(return_value=True)
    mock_save = Mock()

    monkeypatch.setattr(cli, "parse_args", mock_args)

    monkeypatch.setattr(cli, "load_credentials", mock_load)

    monkeypatch.setattr(
        "builtins.input",
        Mock(return_value="test_user"),
    )

    monkeypatch.setattr(
        cli,
        "getpass",
        Mock(return_value="test_password"),
    )

    monkeypatch.setattr(cli, "login", mock_login)

    monkeypatch.setattr(cli, "save_credentials", mock_save)

    # Act
    cli.run()

    # Assert
    mock_login.assert_called_once_with("test_user", "test_password")

    mock_save.assert_called_once_with("test_user", "test_password")

    captured = capsys.readouterr()

    assert "本地凭据已保存" in captured.out
    assert "登录成功" in captured.out


def test_first_login_failure(monkeypatch, capsys):
    mock_args = Mock(
        return_value=argparse.Namespace(
            configure=False,
            clear=False,
        )
    )

    mock_load = Mock(return_value=None)
    mock_login = Mock(return_value=False)
    mock_save = Mock()

    monkeypatch.setattr(cli, "parse_args", mock_args)

    monkeypatch.setattr(cli, "load_credentials", mock_load)

    monkeypatch.setattr(
        "builtins.input",
        Mock(return_value="test_user"),
    )

    monkeypatch.setattr(
        cli,
        "getpass",
        Mock(return_value="test_password"),
    )

    monkeypatch.setattr(cli, "login", mock_login)

    monkeypatch.setattr(cli, "save_credentials", mock_save)

    # Act
    cli.run()

    # Assert
    mock_login.assert_called_once_with("test_user", "test_password")

    mock_save.assert_not_called()

    captured = capsys.readouterr()

    assert "登录失败" in captured.out
