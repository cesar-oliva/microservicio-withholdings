from django.apps import AppConfig
import threading


class AdmConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'adm'
    
    def ready(self):
        from apps.adm.controller.company_controller import process_company_file

        def run_background_load():
            try:
                print("🔁 Cargando diccionario al iniciar el servidor...")
                process_company_file()
                print("✅ Diccionario cargado correctamente.")
            except Exception as e:
                print(f"❌ Error al cargar diccionario: {e}")
        # 🧵 Iniciar en segundo plano para no bloquear
        threading.Thread(target=run_background_load).start()