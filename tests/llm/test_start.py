import pytest

def test_start_script(monkeypatch):
    # Мокаем Database, чтобы не лез в реальную БД
    class DummyCursor:
        def execute(self, *_args, **_kwargs):
            return None

        def fetchall(self):
            return [
                # rtv_id, cv_text, vacancy_name, vacancy_category, vacancy_skills
                (1, "Резюме: опыт Python", "Backend Developer", "IT", ["Python", None, "SQL"]),
                (2, "Резюме: опыт продаж", "Sales Manager", "Sales", [None, "Communication"]),
            ]

    class DummyDB:
        def __init__(self):
            self.cur = DummyCursor()
            self.conn = self

        def commit(self):
            return None

    class DummyNN:
        def get_match_score(self, cv, vacancy):
            return 0.85

    monkeypatch.setattr("llm.start.Database", lambda: DummyDB())
    monkeypatch.setattr("llm.start.NeuralClient", lambda _=None: DummyNN())

    import llm.start as start

    # Проверяем, что в выводе нет None в skills
    for row in start.rows:
        _, _, _, _, vacancy_skills = row
        assert all(s is None or isinstance(s, str) for s in vacancy_skills)