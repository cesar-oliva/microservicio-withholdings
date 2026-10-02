from django.apps import AppConfig
import threading
import sys

# Flag global de ejecución
has_run = False

class AdmConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'adm'
    
    def ready(self):

        # Evitar ejecución en procesos secundarios como el autoreloader o tests
        if 'runserver' not in sys.argv:
            return
    
        from apps.adm.controller.company_controller import process_company_file
        from apps.adm.controller.company_controller import refresh_company

        def run_background_load():
            try:
                print("🔁 Cargando diccionario al iniciar el servidor...")
                loaded = process_company_file()
                if not loaded:
                    print("⚠️ No se actualizan empresas porque no se pudo cargar el archivo.")
                    return
                print("✅ Diccionario cargado correctamente.")

                print("🔄 Ejecutando refresh_company después del procesamiento...")
                msg = refresh_company()
                print(f"✅ Refresh terminado: {msg}")

            except Exception as e:
                print(f"❌ Error al cargar diccionario: {e}")
        # 🧵 Iniciar en segundo plano para no bloquear
        threading.Thread(target=run_background_load).start()