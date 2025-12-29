#!/bin/sh

# Tracking ticket: https://accoladeinc.atlassian.net/browse/BAE-4620
# Unicorns from https://accolade365.sharepoint.com/:x:/s/CustomerIntegration/EecgPhJDRPFDs85jPw-ECq0BUbxGqkb3aTGajfkwWc_ukQ?e=vWpflx

# Box (EMO, Care, Assist, Advocacy)
# Group: Box Early Testers (e6036181-9a8c-40b6-8761-971abfe0c21e)
uv run main.py \
  --env PROD \
  --orgid '32b086c2-d26d-4c4b-9821-01a3779106b1' \
  --start-date '2025-12-01' \
  --end-date '2025-12-31' \
  --contractid 'fd5109aa-83a9-4e86-a59e-86cf041c91fc' \
  --contractid '415ae06a-0742-4553-9f73-810103f20d6f' \
  --contractid '7545b6d8-a65c-4abf-970b-dafdbf8bdb82' \
  --contractid 'd8ce7fac-37dc-42c2-8a48-dc9d57f93d6e' \
  --unicornid '63ca3eae-a6a2-480e-a98c-e2d8e6043cd9' \
  --unicornid '42e91882-6b0b-4304-adb0-07b46bccb2a2' \
  --unicornid '2826816a-4e5d-4856-a677-f38a9b69446b' \
  --unicornid '930019dd-a33d-45b8-97fe-a01a187c286d' \
  --unicornid 'b8724fa6-0d8b-425f-ba71-50119b341b1a' \
  --unicornid '1c441ef8-4bca-4591-8b6f-ba9eabdb5b27' \
  --unicornid '3d8c26d0-f224-4d11-92d1-5301b5738cb8' \
  --unicornid '7e0642e1-7c97-4d9f-87d5-c843aebce5c3' \
  --unicornid 'ecdd9a95-e5ca-4088-b006-3aeb5a5595ac' \
  --unicornid '125ee61e-9a8c-4dd0-8fc9-977c7c0c4fb3'