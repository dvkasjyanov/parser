-- Создание таблицы applicant
CREATE TABLE IF NOT EXISTS public.applicant (
	id integer GENERATED ALWAYS AS IDENTITY NOT NULL,
	full_name varchar,
	phone varchar,
	email varchar,
	birthday date,
	region_id integer NOT NULL,
	CONSTRAINT applicant_pk PRIMARY KEY (id),
	CONSTRAINT applicant_region_fk FOREIGN KEY (region_id) REFERENCES public.region(id)
);

-- Создание таблицы cv
CREATE TABLE IF NOT EXISTS public.cv (
	id int4 GENERATED ALWAYS AS IDENTITY NOT NULL,
	"text" text NULL,
	"source" varchar NULL,
	update_date timestamp with time zone NULL,
	created_at timestamp DEFAULT now() NOT NULL,  
    -- поле с двумя языками сразу
	text_tsv tsvector GENERATED ALWAYS AS (
    	to_tsvector('russian', coalesce("text", '')) ||
    	to_tsvector('english', coalesce("text", ''))
  	) STORED,
  	CONSTRAINT cv_pk PRIMARY KEY (id)
);

-- Индекс для быстрого поиска
CREATE INDEX IF NOT EXISTS idx_cv_text_tsv
  	ON public.cv
	USING GIN (text_tsv);

-- Создание таблицы resume
CREATE TABLE IF NOT EXISTS public.resume (
	id integer GENERATED ALWAYS AS IDENTITY NOT NULL,
	vacancy varchar,
	salary int,
	additional_info varchar,
	applicant_id integer NOT NULL,
	cv_id int4 NOT NULL,
	CONSTRAINT resume_pk PRIMARY KEY (id),
	CONSTRAINT resume_applicant_fk FOREIGN KEY (applicant_id) REFERENCES public.applicant(id) ON DELETE CASCADE,
	CONSTRAINT resume_cv_fk FOREIGN KEY (id) REFERENCES public.cv(id) ON DELETE CASCADE
);

-- Создание таблицы skill
CREATE TABLE IF NOT EXISTS public.skill (
	id integer GENERATED ALWAYS AS IDENTITY NOT NULL,
	"name" varchar NOT NULL UNIQUE,
	CONSTRAINT skill_pk PRIMARY KEY (id)
);

-- Создание таблицы связи resume и skill
CREATE TABLE IF NOT EXISTS public.resume_to_skill (
	id integer GENERATED ALWAYS AS IDENTITY NOT NULL,
	resume_id integer NOT NULL,
	skill_id integer NOT NULL,
	CONSTRAINT resume_skill_pk PRIMARY KEY (id),
	CONSTRAINT resume_skill_resume_fk FOREIGN KEY (resume_id) REFERENCES public.resume(id) ON DELETE CASCADE,
	CONSTRAINT resume_skill_skill_fk FOREIGN KEY (skill_id) REFERENCES public.skill(id) ON DELETE CASCADE
);

-- Создание таблицы experience
CREATE TABLE IF NOT EXISTS public.experience (
	id integer GENERATED ALWAYS AS IDENTITY NOT NULL,
	company varchar,
	"position" varchar,
	start_date date,
	end_date date,
	resume_id integer NOT NULL,
	category varchar,
	CONSTRAINT experience_pk PRIMARY KEY (id),
	CONSTRAINT experience_resume_fk FOREIGN KEY (resume_id) REFERENCES public.resume(id) ON DELETE CASCADE
);

-- Создание таблицы education
CREATE TABLE IF NOT EXISTS public.education (
	id integer GENERATED ALWAYS AS IDENTITY NOT NULL,
	institution varchar NULL,
	major varchar NULL,
	"level" varchar NULL,
	start_year date,
	end_year date NULL,
	resume_id integer NOT NULL,
	CONSTRAINT education_pk PRIMARY KEY (id),
	CONSTRAINT education_resume_fk FOREIGN KEY (resume_id) REFERENCES public.resume(id) ON DELETE CASCADE
);