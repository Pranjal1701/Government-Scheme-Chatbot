-- Admin analytics tables for the Streamlit admin dashboard.
-- Run this whole file in Supabase SQL Editor.

create extension if not exists pgcrypto;

create table if not exists admins (
    id uuid primary key default gen_random_uuid(),
    email text unique not null,
    password_hash text not null,
    full_name text,
    role text default 'admin',
    is_active boolean default true,
    created_at timestamptz default now()
);

create index if not exists idx_admins_email on admins (email);

create table if not exists scheme_views (
    id uuid primary key default gen_random_uuid(),
    scheme_name text not null,
    user_id uuid,
    source text default 'app',
    created_at timestamptz default now()
);

create index if not exists idx_scheme_views_created_at on scheme_views (created_at desc);
create index if not exists idx_scheme_views_scheme_name on scheme_views (scheme_name);
create index if not exists idx_scheme_views_user_id on scheme_views (user_id);

create table if not exists fraud_reports (
    id uuid primary key default gen_random_uuid(),
    user_id uuid,
    message text not null,
    verdict text,
    confidence text,
    reasoning text,
    flags text[],
    created_at timestamptz default now()
);

create index if not exists idx_fraud_reports_created_at on fraud_reports (created_at desc);
create index if not exists idx_fraud_reports_verdict on fraud_reports (verdict);
create index if not exists idx_fraud_reports_user_id on fraud_reports (user_id);
