"""Перевірка робочого середовища для курсу «Конструювання ПЗ»."""

import os
import platform
import shutil
import subprocess
import sys

MIN_PYTHON = (3, 12)


def python_is_supported() -> bool:
    """Чи не старіша версія Python за мінімально потрібну."""
    return sys.version_info >= MIN_PYTHON


def in_codespaces() -> bool:
    """Чи запущено програму в GitHub Codespaces."""
    return os.environ.get("CODESPACES") == "true"


def git_version() -> str | None:
    """Версія git або None, якщо git не встановлено."""
    git = shutil.which("git")
    if git is None:
        return None
    result = subprocess.run(
        [git, "--version"], capture_output=True, text=True, check=False
    )
    return result.stdout.strip() or None


def main() -> int:
    """Друкує відомості про середовище; код 0 — усе гаразд, 1 — є проблеми."""
    print(f"Python: {platform.python_version()}")
    print(f"ОС: {platform.system()} {platform.release()}")
    print(f"GitHub Codespaces: {'так' if in_codespaces() else 'ні'}")
    git = git_version()
    print(f"Git: {git or 'не знайдено'}")

    problems = []
    if not python_is_supported():
        problems.append("потрібен Python 3.12 або новіший")
    if git is None:
        problems.append("не знайдено git")

    if problems:
        print("Проблеми: " + "; ".join(problems))
        return 1
    print("Середовище готове до роботи.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
