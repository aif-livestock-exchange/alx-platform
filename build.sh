#!/usr/bin/env bash
set -e

echo "Installing ALX production dependencies"
python -m pip install -r requirements-production.txt

echo "Checking production configuration"
python manage.py check --settings=config.production

echo "Collecting static files"
python manage.py collectstatic --noinput --settings=config.production

echo "ALX BUILD COMPLETED"
