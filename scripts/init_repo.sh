#!/usr/bin/env bash
# Создаёт git-репозиторий: main + feature-ветки по модулям.
# Перед запуском настройте свои данные:
#   git config --global user.name "Ваше имя"
#   git config --global user.email "you@example.com"
set -e
git init -b main
git add .
git commit -m "chore: initial project skeleton"
for b in file-manager processors converters cli; do
  git branch "feature/$b"
done
git branch -a
echo
echo "Далее: git remote add origin <URL репозитория> && git push -u origin --all"
