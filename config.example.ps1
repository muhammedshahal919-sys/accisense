# Optional local settings. Copy this file to local-config.ps1 before editing.
# Load it with: . .\local-config.ps1
$env:DJANGO_DEBUG = "1"
$env:DJANGO_ALLOWED_HOSTS = "127.0.0.1,localhost"
$env:ACCISENSE_DB_ENGINE = "sqlite"

# Optional: set a persistent local secret to keep sessions across server restarts.
# Generate one using: python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
# $env:DJANGO_SECRET_KEY = "replace-with-your-generated-local-key"

# Optional MySQL settings, after installing requirements-mysql.txt.
# $env:ACCISENSE_DB_ENGINE = "mysql"
# $env:MYSQL_DATABASE = "accisense"
# $env:MYSQL_USER = "accisense"
# $env:MYSQL_PASSWORD = "set-your-local-database-password"
# $env:MYSQL_HOST = "127.0.0.1"
# $env:MYSQL_PORT = "3306"

