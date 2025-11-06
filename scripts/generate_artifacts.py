"""
Genera los entregables siguientes mediante ejecución de scripts ya incluidos:
- docs/Matriz_Riesgo_RPN.xlsx
- metrics/dashboard_dia_1.html .. dashboard_dia_5.html (snapshots)
- Presentacion_Release.pptx (5 slides)

Ejecutar con:
C:/Users/USER/AppData/Local/Microsoft/WindowsApps/python3.11.exe scripts/generate_artifacts.py
"""
import pandas as pd
import os
import shutil
from datetime import datetime

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(BASE, 'docs')
METRICS = os.path.join(BASE, 'metrics')

os.makedirs(DOCS, exist_ok=True)

# 1) Matriz_Riesgo_RPN.xlsx
rpn_data = [
    ('REQ-001','Autenticación de usuarios',72),
    ('REQ-002','Búsqueda de habitaciones',120),
    ('REQ-003','Proceso de reserva',108),
    ('REQ-004','Procesamiento de pagos',60),
    ('REQ-005','Validación de disponibilidad',96),
    ('REQ-006','Gestión de sesiones',42),
    ('REQ-007','Cálculo de precios',54),
    ('REQ-008','Cancelación de reservas',42),
    ('REQ-009','Gestión de base de datos',80),
    ('REQ-010','Validación de fechas',64),
]

df_rpn = pd.DataFrame(rpn_data, columns=['ID Requisito','Requisito','RPN'])
df_rpn = df_rpn.sort_values(by='RPN', ascending=False)
excel_path = os.path.join(DOCS, 'Matriz_Riesgo_RPN.xlsx')
df_rpn.to_excel(excel_path, index=False)
print('Generado:', excel_path)

# 2) Generar 5 snapshots del dashboard HTML (se copiará el dashboard.html existente o se generará)
# Llamamos al script metrics/run_dashboard.py desde aquí para asegurarnos que exista dashboard.html
run_script = os.path.join(METRICS, 'run_dashboard.py')
python_exec = 'C:/Users/USER/AppData/Local/Microsoft/WindowsApps/python3.11.exe'

# Ejecutar una vez para generar dashboard.html
os.system(f'"{python_exec}" "{run_script}" html')

for i in range(1,6):
    src = os.path.join(METRICS, 'dashboard.html')
    dst = os.path.join(DOCS, f'dashboard_dia_{i}.html')
    if os.path.exists(src):
        # Añadir marca de tiempo dentro copia para diferenciar
        with open(src, 'r', encoding='utf-8') as f:
            content = f.read()
        content = content.replace('<title>Dashboard de Métricas de Testing</title>', f'<title>Dashboard día {i} - {datetime.now().isoformat()}</title>')
        with open(dst, 'w', encoding='utf-8') as f:
            f.write(content)
        print('Snapshot generado:', dst)
    else:
        print('dashboard.html no encontrado, omitiendo snapshot', i)

# 3) Crear Presentacion_Release.pptx (5 slides)
try:
    from pptx import Presentation
    from pptx.util import Inches

    prs = Presentation()
    slides_content = [
        ('Resumen Ejecutivo', 'Decisión final sobre release\nAlcance y objetivos'),
        ('Estado de Calidad', 'Cobertura objetivo: 80%\nDefectos críticos: revisar'),
        ('Riesgos Prioritarios', '1. Búsqueda de habitaciones (RPN 120)\n2. Proceso de reserva (RPN 108)'),
        ('Métricas Clave', 'Tasa de resolución\nTendencia de defectos\nCobertura de código'),
        ('Decisión y Próximos Pasos', 'Go/No-Go\nPlan de mitigación y fechas')
    ]

    for title, body in slides_content:
        slide = prs.slides.add_slide(prs.slide_layouts[1])
        slide.shapes.title.text = title
        tx = slide.shapes.placeholders[1].text = body

    pptx_path = os.path.join(BASE, 'Presentacion_Release.pptx')
    prs.save(pptx_path)
    print('Presentación generada:', pptx_path)
except Exception as e:
    print('No se pudo generar la presentación:', e)

print('\nArtifacts generation finished')
