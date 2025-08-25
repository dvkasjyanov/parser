-- Создание таблицы applicant
CREATE TABLE IF NOT EXISTS public.applicant (
	id integer GENERATED ALWAYS AS IDENTITY NOT NULL,
	full_name varchar NOT NULL,
	phone varchar NULL,
	email varchar NOT NULL,
	city varchar NULL,
	birthday date NULL,
	CONSTRAINT applicant_pk PRIMARY KEY (id),
	CONSTRAINT applicant_unique_phone UNIQUE (phone),
	CONSTRAINT applicant_unique_email UNIQUE (email)
);

-- Создание таблицы cv_file
-- CREATE TABLE IF NOT EXISTS public.cv_file (
-- 	id integer GENERATED ALWAYS AS IDENTITY NOT NULL,
-- 	file_data bytea NOT NULL,
-- 	CONSTRAINT cv_file_pk PRIMARY KEY (id),
-- 	CONSTRAINT cv_file_unique_binary UNIQUE (file_data)
-- );

-- Создание таблицы resume
CREATE TABLE IF NOT EXISTS public.resume (
	id integer GENERATED ALWAYS AS IDENTITY NOT NULL,
	vacancy varchar NULL,
	salary integer NULL,
	additional_info varchar NULL,
	applicant_id integer NOT NULL,
	-- cv_file_id integer NOT NULL,
	CONSTRAINT resume_pk PRIMARY KEY (id),
	CONSTRAINT resume_applicant_fk FOREIGN KEY (applicant_id) REFERENCES public.applicant(id),
    -- CONSTRAINT resume_cv_file_fk FOREIGN KEY (cv_file_id) REFERENCES public.cv_file(id)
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
	CONSTRAINT resume_skill_resume_fk FOREIGN KEY (resume_id) REFERENCES public.resume(id),
	CONSTRAINT resume_skill_skill_fk FOREIGN KEY (skill_id) REFERENCES public.skill(id)
);

-- Создание таблицы experience
CREATE TABLE IF NOT EXISTS public.experience (
	id integer GENERATED ALWAYS AS IDENTITY NOT NULL,
	company varchar NULL,
	"position" varchar NULL,
	start_date date NULL,
	end_date date NULL,
	resume_id integer NOT NULL,
	CONSTRAINT experience_pk PRIMARY KEY (id),
	CONSTRAINT experience_resume_fk FOREIGN KEY (resume_id) REFERENCES public.resume(id)
);

-- Создание таблицы education
CREATE TABLE IF NOT EXISTS public.education (
	id integer GENERATED ALWAYS AS IDENTITY NOT NULL,
	institution varchar NULL,
	major varchar NULL,
	"level" varchar NULL,
	start_year integer NULL,
	end_year integer NULL,
	resume_id integer NOT NULL,
	CONSTRAINT education_pk PRIMARY KEY (id),
	CONSTRAINT education_resume_fk FOREIGN KEY (resume_id) REFERENCES public.resume(id)
);






