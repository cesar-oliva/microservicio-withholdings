from django.core.management.base import BaseCommand
import os


class Command(BaseCommand):
    help = 'Carga el diccionario y ejecuta refresh_company'

    def handle(self, *args, **kwargs):
        from apps.adm.controller.company_controller import process_company_file
        from apps.adm.controller.company_controller import refresh_company

        self.stdout.write("🔁 Cargando diccionario...")

        loaded = process_company_file()

        if not loaded:
            self.stderr.write(
                self.style.WARNING(
                    'No se actualizan empresas porque no se pudo cargar el archivo.'
                )
            )
            return

        self.stdout.write("✅ Diccionario cargado correctamente.")

        self.stdout.write("🔄 Ejecutando refresh_company...")

        msg = refresh_company()

        self.stdout.write(f"✅ Refresh terminado: {msg}")
        print(f"🧠 PID actual: {os.getpid()}")