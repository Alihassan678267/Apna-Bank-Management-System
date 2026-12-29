--
-- PostgreSQL database dump
--

\restrict 18TnE7EvPI86tO5gOtc5wL3TfX5GkLtzkwEMOGeKNBeKjC7AKQKutOot09vwjbB

-- Dumped from database version 18.6
-- Dumped by pg_dump version 18.6

-- Started on 2026-12-22 22:03:39

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- TOC entry 221 (class 1259 OID 30735)
-- Name: accounts; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.accounts (
    acc_no integer NOT NULL,
    customer_id integer,
    type character varying(20),
    balance numeric(12,2) DEFAULT 0,
    created_at timestamp without time zone DEFAULT now(),
    status character varying(20) DEFAULT 'Active'::character varying,
    CONSTRAINT accounts_type_check CHECK (((type)::text = ANY ((ARRAY['Saving'::character varying, 'Current'::character varying])::text[])))
);


ALTER TABLE public.accounts OWNER TO postgres;

--
-- TOC entry 220 (class 1259 OID 30723)
-- Name: customers; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.customers (
    customer_id integer NOT NULL,
    full_name character varying(100) NOT NULL,
    cnic character varying(15) NOT NULL,
    phone character varying(15),
    created_at timestamp without time zone DEFAULT now()
);


ALTER TABLE public.customers OWNER TO postgres;

--
-- TOC entry 219 (class 1259 OID 30722)
-- Name: customers_customer_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.customers_customer_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.customers_customer_id_seq OWNER TO postgres;

--
-- TOC entry 4940 (class 0 OID 0)
-- Dependencies: 219
-- Name: customers_customer_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.customers_customer_id_seq OWNED BY public.customers.customer_id;


--
-- TOC entry 223 (class 1259 OID 30750)
-- Name: transactions; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.transactions (
    txn_id integer NOT NULL,
    acc_no integer,
    txn_type character varying(20),
    amount numeric(12,2) NOT NULL,
    to_acc_no integer,
    created_at timestamp without time zone DEFAULT now(),
    CONSTRAINT transactions_txn_type_check CHECK (((txn_type)::text = ANY ((ARRAY['Deposit'::character varying, 'Withdraw'::character varying, 'Transfer'::character varying, 'New Account'::character varying])::text[])))
);


ALTER TABLE public.transactions OWNER TO postgres;

--
-- TOC entry 222 (class 1259 OID 30749)
-- Name: transactions_txn_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.transactions_txn_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.transactions_txn_id_seq OWNER TO postgres;

--
-- TOC entry 4941 (class 0 OID 0)
-- Dependencies: 222
-- Name: transactions_txn_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.transactions_txn_id_seq OWNED BY public.transactions.txn_id;


--
-- TOC entry 4764 (class 2604 OID 30726)
-- Name: customers customer_id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.customers ALTER COLUMN customer_id SET DEFAULT nextval('public.customers_customer_id_seq'::regclass);


--
-- TOC entry 4769 (class 2604 OID 30753)
-- Name: transactions txn_id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.transactions ALTER COLUMN txn_id SET DEFAULT nextval('public.transactions_txn_id_seq'::regclass);


--
-- TOC entry 4932 (class 0 OID 30735)
-- Dependencies: 221
-- Data for Name: accounts; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.accounts (acc_no, customer_id, type, balance, created_at, status) FROM stdin;
1001	1	Saving	400.00	2026-12-08 18:16:35.562178	Active
1002	2	Current	3500.00	2026-12-08 18:16:35.562178	Active
1004	4	Saving	200.00	2026-12-13 09:41:49.857357	Active
1003	3	Saving	3000.00	2026-12-08 18:16:35.562178	Active
1005	6	Saving	1000.00	2026-12-22 21:03:43.955929	Active
\.


--
-- TOC entry 4931 (class 0 OID 30723)
-- Dependencies: 220
-- Data for Name: customers; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.customers (customer_id, full_name, cnic, phone, created_at) FROM stdin;
1	Ali Hassan	35202-1234567-1	0300-1111111	2026-12-08 18:16:35.562178
2	Ahmed Hassan	35202-1234567-2	0300-2222222	2026-12-08 18:16:35.562178
4	Abdul Qaduoos	35202-2453202-1	0300-1234567	2026-12-13 09:41:49.846608
3	Saad Ahmed Faraz	3130412345678	03001234567	2026-12-08 18:16:35.562178
6	Hammad	3130412345677	03001234566	2026-12-22 21:03:43.955929
\.


--
-- TOC entry 4934 (class 0 OID 30750)
-- Dependencies: 223
-- Data for Name: transactions; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.transactions (txn_id, acc_no, txn_type, amount, to_acc_no, created_at) FROM stdin;
1	1001	Deposit	500.00	\N	2026-12-08 18:27:39.60218
2	1001	Withdraw	200.00	\N	2026-12-08 18:29:52.125826
3	1001	Transfer	1000.00	1002	2026-12-08 18:34:33.033096
4	1001	Deposit	500.00	\N	2026-12-08 18:38:51.909372
5	1001	Deposit	100.00	\N	2026-12-13 09:39:00.850894
6	1004	New Account	200.00	\N	2026-12-13 09:41:49.860667
8	1001	Deposit	500.00	\N	2026-12-21 17:47:54.335204
9	1001	Withdraw	500.00	\N	2026-12-21 17:49:53.282258
10	1001	Transfer	500.00	1002	2026-12-21 17:54:05.23913
11	1005	New Account	1000.00	\N	2026-12-22 21:03:43.955929
\.


--
-- TOC entry 4942 (class 0 OID 0)
-- Dependencies: 219
-- Name: customers_customer_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.customers_customer_id_seq', 6, true);


--
-- TOC entry 4943 (class 0 OID 0)
-- Dependencies: 222
-- Name: transactions_txn_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.transactions_txn_id_seq', 11, true);


--
-- TOC entry 4778 (class 2606 OID 30743)
-- Name: accounts accounts_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.accounts
    ADD CONSTRAINT accounts_pkey PRIMARY KEY (acc_no);


--
-- TOC entry 4774 (class 2606 OID 30734)
-- Name: customers customers_cnic_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.customers
    ADD CONSTRAINT customers_cnic_key UNIQUE (cnic);


--
-- TOC entry 4776 (class 2606 OID 30732)
-- Name: customers customers_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.customers
    ADD CONSTRAINT customers_pkey PRIMARY KEY (customer_id);


--
-- TOC entry 4780 (class 2606 OID 30759)
-- Name: transactions transactions_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.transactions
    ADD CONSTRAINT transactions_pkey PRIMARY KEY (txn_id);


--
-- TOC entry 4781 (class 2606 OID 30744)
-- Name: accounts accounts_customer_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.accounts
    ADD CONSTRAINT accounts_customer_id_fkey FOREIGN KEY (customer_id) REFERENCES public.customers(customer_id) ON DELETE CASCADE;


--
-- TOC entry 4782 (class 2606 OID 30760)
-- Name: transactions transactions_acc_no_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.transactions
    ADD CONSTRAINT transactions_acc_no_fkey FOREIGN KEY (acc_no) REFERENCES public.accounts(acc_no) ON DELETE CASCADE;


-- Completed on 2026-12-22 22:03:39

--
-- PostgreSQL database dump complete
--

\unrestrict 18TnE7EvPI86tO5gOtc5wL3TfX5GkLtzkwEMOGeKNBeKjC7AKQKutOot09vwjbB

