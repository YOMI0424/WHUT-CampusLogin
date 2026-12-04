import keyring

from campus_login.config import SERVICE_NAME


def save_credentials(username: str, password: str) -> None:
    keyring.set_password(
        SERVICE_NAME,
        username,
        password,
    )


def load_credentials() -> tuple[str, str] | None:
    credentials = keyring.get_credential(
        SERVICE_NAME,
        None,
    )

    if credentials is None:
        return None

    return credentials.username, credentials.password


def clear_credentials() -> bool:
    credentials = load_credentials()

    if credentials is None:
        return False

    username, _ = credentials

    keyring.delete_password(SERVICE_NAME, username)

    return True
