#!/bin/sh

# Tracking ticket: https://accoladeinc.atlassian.net/browse/BAE-4620
# Unicorns from https://accolade365.sharepoint.com/:x:/s/CustomerIntegration/EecgPhJDRPFDs85jPw-ECq0BUbxGqkb3aTGajfkwWc_ukQ?e=vWpflx

# Chatsworth Products Inc (EMO, Care, Advocacy)
uv run main.py \
  --env PROD \
  --orgid '76b109f6-e15c-43c2-9f1a-66ba243c417c' \
  --start-date '2025-12-01' \
  --end-date '2025-12-31' \
  --contractid '93f9d890-8b52-4522-85cd-65e558ebda36' \
  --contractid 'b5f185a3-97d1-4a39-b23d-4818810ac7be' \
  --contractid 'c48fde9a-46c5-4729-832f-bf032d0c644c' \
  --unicornid '175fa75d-e1c4-4504-8aed-4f63163738e2' \
  --unicornid '2475b521-7d41-48ee-9641-c27d45aaf717' \
  --unicornid 'f123b527-10b6-474d-9ca6-d8e121df652d'
