import shutil
from datetime import datetime
from pathlib import Path
from django.core.management.base import BaseCommand
from django.conf import settings


class Command(BaseCommand):
    help = "Copia el archivo SQLite a la carpeta backups/ con timestamp"

    def handle(self, *args, **options):
        db_path = Path(settings.DATABASES['default']['NAME'])
        backups_dir = Path(settings.BASE_DIR) / 'backups'
        backups_dir.mkdir(parents=True, exist_ok=True)
        ts = datetime.now().strftime('%Y%m%d_%H%M%S')
        dest = backups_dir / f'servicios_{ts}.sqlite3'
        shutil.copy2(db_path, dest)
        self.stdout.write(self.style.SUCCESS(f'Backup creado: {dest}'))


