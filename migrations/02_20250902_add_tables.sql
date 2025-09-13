-- "Справочник" region
CREATE TABLE IF NOT EXISTS public.region (
	id int GENERATED ALWAYS AS IDENTITY NOT NULL,
	"name" varchar NOT NULL,
	avg_salary int NULL,
	CONSTRAINT region_pk PRIMARY KEY (id),
	CONSTRAINT region_unique UNIQUE ("name")
);

-- Создание таблицы vacancy
CREATE TABLE IF NOT EXISTS public.vacancy (
    id int GENERATED ALWAYS AS IDENTITY NOT NULL,
	"name" varchar NOT NULL,
	status varchar NULL,
	category varchar NULL,
	salary int4 NULL,
	opened_at date NULL,
	closed_at date NULL,
	deadline date NULL,
	region_id int4 NULL,
	CONSTRAINT vacancy_pk PRIMARY KEY (id),
	CONSTRAINT vacancy_region_fk FOREIGN KEY (region_id) REFERENCES public.region(id)
);

-- Таблица связи resume и vacancy (many-to-many)
CREATE TABLE IF NOT EXISTS public.resume_to_vacancy (
	id int4 GENERATED ALWAYS AS IDENTITY NOT NULL,
	resume_id int4 NOT NULL,
	vacancy_id int4 NOT NULL,
	CONSTRAINT resume_to_vacancy_pk PRIMARY KEY (id),
	CONSTRAINT resume_to_vacancy_resume_fk FOREIGN KEY (resume_id) REFERENCES public.resume(id),
	CONSTRAINT resume_to_vacancy_vacancy_fk FOREIGN KEY (vacancy_id) REFERENCES public.vacancy(id)
);

-- Таблица связи skill и resume
CREATE TABLE IF NOT EXISTS public.skill_to_vacancy (
    id int4 GENERATED ALWAYS AS IDENTITY NOT NULL,
    skill_id int4 NOT NULL,
    vacancy_id int4 NOT NULL,
    CONSTRAINT skill_to_vacancy_pk PRIMARY KEY (id),
    CONSTRAINT skill_to_vacancy_skill_fk FOREIGN KEY (skill_id) REFERENCES public.skill(id),
    CONSTRAINT skill_to_vacancy_vacancy_fk FOREIGN KEY (vacancy_id) REFERENCES public.vacancy(id)
);

-- Таблица progress продвижения резюме по данной вакансии
CREATE TABLE IF NOT EXISTS public.progress (
	id int4 GENERATED ALWAYS AS IDENTITY NOT NULL,
	resume_to_vacancy_id int4 NULL,
	stage varchar NULL,
	stage_date date NULL,
	CONSTRAINT progress_pk PRIMARY KEY (id),
	CONSTRAINT progress_resume_to_vacancy_fk FOREIGN KEY (resume_to_vacancy_id) REFERENCES public.resume_to_vacancy(id)
);

-- Таблица resume_to_vacancy_score для оценки соответствия резюме данной вакансии
CREATE TABLE IF NOT EXISTS resume_to_vacancy_score (
    id SERIAL PRIMARY KEY,
    resume_to_vacancy_id INT REFERENCES resume_to_vacancy(id) ON DELETE CASCADE,
    match_score INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);