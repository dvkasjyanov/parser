CREATE TABLE IF NOT EXISTS public.t1_details (
	id varchar DEFAULT gen_random_uuid() NOT NULL,
	t1_code varchar NOT NULL,
	from_date date NULL,
	"position" varchar NULL,
	ins_date timestamp with time zone DEFAULT now() NULL,
	CONSTRAINT t1_details_pk PRIMARY KEY (id),
	CONSTRAINT t1_details_t1_fk FOREIGN KEY (t1_code) REFERENCES public.t1(id)
);