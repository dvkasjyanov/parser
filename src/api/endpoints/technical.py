from fastapi import APIRouter, Request

from models.technical_models import *
from database.sql import technical 

technical_router = APIRouter(tags=["Technical"])


@technical_router.post(
    "/technical/update_stage",
    summary="Обновить этап резюме",
    description="Изменяет этап резюме на данной вакансии по его ID.",
    response_model=UpdateStageResponse
)
def update_stage(body: UpdateStageRequest, request: Request):
    db = request.app.state.db

    try:
        db.cur.execute(technical.new_stage, (body.rtv_id, body.stage))
        db.conn.commit()
        return UpdateStageResponse(update_stage="ok")
    except Exception as e:
        db.conn.rollback()
        return UpdateStageResponse(update_stage=f"error {e}")


@technical_router.post(
    "/technical/update_vacancy_status",
    summary="Обновить статус вакансии",
    description="Изменяет статус вакансии по ее ID.",
    response_model=UpdateVacancyStatusResponse
)
def update_vacancy_status(body: UpdateVacancyStatusRequest, request: Request):
    db = request.app.state.db
    
    db.cur.execute(technical.update_vacancy_status, (body.status, body.vacancy_id))
    if db.cur.rowcount == 0:
        return UpdateVacancyStatusResponse(update_vacancy_status="vacancy_id doesn't exist or already archived")
    db.conn.commit()
    
    return UpdateVacancyStatusResponse(update_vacancy_status="succesfully updated status")


@technical_router.post(
    "/technical/add_vacancy",
    summary="Добавить вакансию",
    description="Создает новую вакансию с заданными параметрами и привязывает к ней навыки.",
    response_model=AddVacancyResponse
)
def add_vacancy(body: AddVacancyRequest, request: Request):
    db = request.app.state.db
    
    try:
        db.cur.execute(technical.add_vacancy, (body.name, body.category, body.salary, body.region, body.closed_at, body.deadline))
        vacancy_id = db.cur.fetchone()[0]
        for skill in body.skills:
            db.cur.execute(technical.skill_id, (skill,))
            res = db.cur.fetchone()
            if res:
                skill_id = res[0]
                db.cur.execute(technical.add_skill_to_vacancy, (skill_id, vacancy_id))
        db.conn.commit()
    except Exception as e:
        db.conn.rollback()
        return AddVacancyResponse(add_vacancy=f"error {e}")
    
    db.conn.commit()
    return AddVacancyResponse(add_vacancy=str(vacancy_id))

@technical_router.post(
    "/technical/add_skill",
    summary="Добавить новый навык",
    description="Добавляет новый навык в справочник skill.",
    response_model=AddSkillResponse
)
def add_skill(body: AddSkillRequest, request: Request):
    db = request.app.state.db
    
    try:
        db.cur.execute(technical.add_skill, (body.name,))
    except Exception as e:
        db.conn.rollback()
        return AddSkillResponse(add_skill=f"error {e}")
    
    db.conn.commit()
    return AddSkillResponse(add_skill="succesfully added skill")

@technical_router.post(
    "/technical/add_region",
    summary="Добавить новый регион",
    description="Добавляет новый город в справочник region.",
    response_model=AddRegionResponse
)
def add_skill(body: AddRegionRequest, request: Request):
    db = request.app.state.db
    
    try:
        db.cur.execute(technical.add_region, (body.name,))
    except Exception as e:
        db.conn.rollback()
        return AddRegionRequest(add_region=f"error {e}")
    
    db.conn.commit()
    return AddRegionRequest(add_region="succesfully added region")


# @technical_router.post(
#     "/technical/autoreply",
#     summary="Автоответ по email",
#     description="Отправляет письмо кандидату с заданным сообщением.",
#     response_model=AutoreplyResponse
# )
# def autoreply(body: AutoreplyRequest, request: Request):
#     sender = request.app.state.sender
    
#     try:
#         sender.send_msg(body.email, "Устройство на работу", body.msg)
#     except Exception as e:
#         return AutoreplyResponse(autoreply=f"error {e}")
    
#     return AutoreplyResponse(autoreply="Succesfully sent a message")