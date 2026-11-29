from pathlib import Path

import pytest

from config import settings
from tools.allure.environment import create_allure_environment_file


@pytest.fixture(scope="session", autouse=True)
def save_allure_environment_file(pytestconfig: pytest.Config):
    yield

    report_dir = pytestconfig.getoption("--alluredir", default=None)
    results_dir = Path(report_dir) if report_dir else settings.allure_results_dir
    create_allure_environment_file(results_dir)
