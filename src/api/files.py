from fastapi import APIRouter, File, UploadFile
from fastapi import HTTPException

from src.domain.exceptions import InvalidFileFormatError
from src.celery_tasks.tasks import process_file_task
from src.infrastructure.container import build_local_file_storage

router = APIRouter(tags=["Работа с файлами"])
file_storage = build_local_file_storage()


@router.post("/public/report/export", summary="Экспорт статистики по словам в текстовом файле")
async def words_stat_exporter(file: UploadFile = File(description="Текстовый файл")):
    if file.content_type != "text/plain":
        domain_error = InvalidFileFormatError(file.content_type)
        raise HTTPException(status_code=422, detail="Неверный формат файла") from domain_error

    if not file.filename:
        raise HTTPException(status_code=422, detail="Имя файла не указано")

    stored_paths = file_storage.build_paths(file.filename)
    file_storage.save_upload(stored_paths.input_path, await file.read())

    process_file_task.delay(stored_paths.input_path, stored_paths.output_path)
    return {"status": "OK"}
