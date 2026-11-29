from pathlib import Path

from config import settings


def create_allure_environment_file(results_dir: Path) -> None:
    environment = settings.model_dump(mode="json")
    environment["allure_results_dir"] = str(results_dir)
    items = [f"{key}={value}" for key, value in environment.items()]
    properties = "\n".join(items).replace("\\", "\\\\")
    (results_dir / "environment.properties").write_text(
        properties + "\n", encoding="utf-8"
    )
