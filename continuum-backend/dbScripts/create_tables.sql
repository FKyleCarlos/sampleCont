-- Drop existing tables if they exist
DROP TABLE IF EXISTS ctnm_journal_entries;
DROP TABLE IF EXISTS ctnm_users;

-- Drop existing sequences if they exist
DROP SEQUENCE IF EXISTS ctnm_alumni_seq;
DROP SEQUENCE IF EXISTS ctnm_partner_seq;
DROP SEQUENCE IF EXISTS ctnm_journal_entry_seq;

-- Create sequences for userID and journal entry IDs
CREATE SEQUENCE ctnm_alumni_seq
    START WITH 1000000
    INCREMENT BY 1;

CREATE SEQUENCE ctnm_partner_seq
    START WITH 2000000
    INCREMENT BY 1;

CREATE SEQUENCE ctnm_journal_entry_seq
    START WITH 1
    INCREMENT BY 1;

-- Create the users table
CREATE TABLE ctnm_users
(
    user_id             int             NOT NULL,
    password            varchar(128)    NOT NULL,
    account_type        int             NOT NULL,
    permissions_level   int             NULL,
    first_name          varchar(30)     NOT NULL,
    last_name           varchar(30)     NOT NULL,
    email               varchar(50)     NOT NULL UNIQUE,
    address             varchar(50)     NOT NULL,
    phone_number        bigint          NOT NULL,
    profile_description varchar(500)    NOT NULL,
    date_of_birth       date            NOT NULL,
    sobriety_date       date            NULL,
    role                varchar(30)     NULL,
    account_created     date            NOT NULL,
    primary_substance   varchar(50)     NULL,
    status              int             NULL,
    last_login          timestamp       NULL,
    last_logout         timestamp       NULL,
    tos_consent         boolean         NOT NULL,
    -- Required Django auth fields
    is_active           boolean         NOT NULL,
    is_staff            boolean         NOT NULL,
    is_superuser        boolean         NOT NULL
);

-- Create the journal entries table
CREATE TABLE ctnm_journal_entries
(
    entry_id            int             NOT NULL,
    user_id             int             NOT NULL,
    title               varchar(40)     NOT NULL,
    contents            varchar(500)    NOT NULL,
    date                date            NOT NULL
);

-- Constraints
ALTER TABLE ctnm_users
  ADD CONSTRAINT pk_ctnm_users PRIMARY KEY(user_id);

ALTER TABLE ctnm_journal_entries
  ADD CONSTRAINT pk_ctnm_journal_entries PRIMARY KEY(entry_id),
  ADD CONSTRAINT fk_journal_user FOREIGN KEY(user_id)
      REFERENCES ctnm_users (user_id) ON DELETE CASCADE;
