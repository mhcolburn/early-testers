#!/bin/sh

# Tracking ticket: https://accoladeinc.atlassian.net/browse/BAE-4620
# Unicorns from https://accolade365.sharepoint.com/:x:/s/CustomerIntegration/EecgPhJDRPFDs85jPw-ECq0BUbxGqkb3aTGajfkwWc_ukQ?e=vWpflx

# Milestone Technologies (EMO, Care, Advocacy)
uv run main.py \
  --env PROD \
  --orgid 'd04807e5-6988-4400-a90f-0b078472404f' \
  --start-date '2025-12-01' \
  --end-date '2025-12-31' \
  --contractid 'ca10388a-0f1c-4d0b-9be4-e41cdc82ca06' \
  --contractid '1bf36738-fb1b-48d3-8872-442652c902ac' \
  --contractid '534701c7-e077-4c40-83d7-621adb0cd5ac' \
  --unicornid '96dcee00-3333-4d24-85ac-55b21c2c53a2' \
  --unicornid '9ff69208-981b-4508-ae4b-f8902e2a5fc5' \
  --unicornid '67f20829-5081-46c9-a5f2-873cd6a0a2b4' \
  --unicornid 'a949ad45-65a7-4ac3-9015-a0c53fc4e687' \
  --unicornid '1ebda6b6-6125-4dc9-ae9f-67618c2558fb' \
  --unicornid '9eb72156-3218-4615-855b-ab8b1c5f10b5' \
  --unicornid 'fd6f8bd4-4946-4653-af16-f3ea7689ce80' \
  --unicornid 'df3fa905-47a2-4a7c-8e55-36e390ee810d'