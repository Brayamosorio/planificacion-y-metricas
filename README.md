Hotel Reservations - Proyecto de Pruebas y Métricas

Contenido del repositorio:
- app/: Código de la API FastAPI (modelos, rutas, base de datos)
- metrics/: Sistema de métricas y dashboard
- docs/: Documentos (análisis, plan de pruebas, matriz de trazabilidad)
- hotel_reservas.db: Base de datos SQLite (generada por script)
- requirements.txt: Dependencias del proyecto

Instrucciones rápidas:
1. Instalar dependencias:
   C:/Users/USER/AppData/Local/Microsoft/WindowsApps/python3.11.exe -m pip install -r requirements.txt

2. Generar la base de datos de ejemplo:
   C:/Users/USER/AppData/Local/Microsoft/WindowsApps/python3.11.exe scripts/create_db.py

3. Ejecutar la API (desde la raíz del proyecto):
   uvicorn app.main:app --reload

4. Ejecutar dashboard de métricas:
   # Consola
   C:/Users/USER/AppData/Local/Microsoft/WindowsApps/python3.11.exe metrics/run_dashboard.py
   # HTML
   C:/Users/USER/AppData/Local/Microsoft/WindowsApps/python3.11.exe metrics/run_dashboard.py html

Entregables generados por scripts:
- hotel_reservas.db
- sistema_metricas.py
- docs/Matriz_Riesgo_RPN.xlsx
- metrics/dashboard_dia_1.html .. dashboard_dia_5.html
- Presentacion_Release.pptx

Contacto: revisar README para más detalles.
