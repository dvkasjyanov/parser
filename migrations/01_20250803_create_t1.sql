CREATE TABLE IF NOT EXISTS public.t1 (
	id varchar DEFAULT gen_random_uuid() NOT NULL,
	CONSTRAINT t1_pk PRIMARY KEY (id)
);