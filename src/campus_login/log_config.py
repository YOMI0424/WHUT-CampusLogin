import logging
from pathlib import Path

def setup_logging() -> None:
    log_dir = Path.home() / ".campus-login"
    log_dir.mkdir(parents = True,exist_ok=True)

    log_file = log_dir / "campus-login.log"
    #在父logger中配置日志等级 输出 格式 子logger自动继承
    logger = logging.getLogger("campus_login")
    logger.setLevel(logging.DEBUG)

    if logger.handlers:
        return

    handler = logging.FileHandler(
        log_file,
        encoding="utf-8"
    )

    formatter = logging.Formatter(
        "%(asctime)s [%(levelname)s] %(name)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    handler.setFormatter(formatter)

    logger.addHandler(handler)
    logger.propagate = False

