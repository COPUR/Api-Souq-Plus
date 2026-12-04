#!/bin/bash
# Kaydı baştan yeniler: Kaneo okuma → repo tarama → kayıt → doğrulama → katalog + Kong yapılandırması → Kong'u yeniden yükle.
# GitHub'a yazmaz; yalnız okur (gh repo clone --depth 1 eksik repolar için). Kaneo'ya yalnız GET.
set -euo pipefail
export PATH=/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin
cd /Users/alicopur/kaneo-pm-work/api-registry
node tools/kaneo-snapshot.mjs
python3 tools/scan.py tools/.cache-kaneo/repos.json 2>/dev/null
python3 tools/build_registry.py
python3 tools/validate.py
python3 tools/generate.py
chmod 600 gateway/generated/kong.yml
docker run --rm --name apigw-tmp-parse -e KONG_DATABASE=off -v "$PWD/gateway/generated/kong.yml:/k.yml:ro" kong:3.9 kong config parse /k.yml
docker exec apigw-kong kong reload >/dev/null && echo "kong reload ok"
echo "{\"ts\":\"$(date -u +%FT%TZ)\",\"actor\":\"kai\",\"stack\":\"apigw\",\"action\":\"kong reload (refresh.sh)\"}" >> /Users/alicopur/kaneo-pm-work/docker-audit.log
