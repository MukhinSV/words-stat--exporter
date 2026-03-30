from src.application.dto import ExportWordsStatisticsCommand
from src.celery_tasks.celery_app import celery_instance
from src.infrastructure.container import (
    build_export_words_statistics_use_case,
    build_local_file_storage,
)


@celery_instance.task
def process_file_task(file_path: str, output_path: str):
    use_case = build_export_words_statistics_use_case()
    file_storage = build_local_file_storage()

    with file_storage.open_binary(file_path) as file:
        return use_case.execute(
            ExportWordsStatisticsCommand(file=file, output_path=output_path)
        )
