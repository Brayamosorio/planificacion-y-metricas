"""
Entrega: sistema_metricas.py
Este script expone 8+ indicadores y funciones para obtenerlos desde la línea de comandos.
"""
import pandas as pd
from datetime import datetime, timedelta
import os

DATA_PATH = os.path.join(os.path.dirname(__file__), 'metrics', 'dataset_defectos.csv')

class SistemaMetricas:
    def __init__(self, ruta_csv=DATA_PATH):
        self.df = pd.read_csv(ruta_csv)
        self.df['fecha'] = pd.to_datetime(self.df['fecha'])

    def cobertura_codigo(self, total_lineas, lineas_cubiertas):
        cobertura = (lineas_cubiertas / total_lineas) * 100 if total_lineas > 0 else 0
        return round(cobertura, 2)

    def total_defectos(self, periodo_dias=30):
        fecha_limite = datetime.now() - timedelta(days=periodo_dias)
        return len(self.df[self.df['fecha'] >= fecha_limite])

    def defectos_criticos(self, periodo_dias=30):
        fecha_limite = datetime.now() - timedelta(days=periodo_dias)
        return len(self.df[(self.df['fecha'] >= fecha_limite) & (self.df['severidad'] == 'Alta')])

    def tasa_resolucion(self):
        total = len(self.df)
        abiertos = len(self.df[self.df['estado'] == 'Abierto'])
        return round((1 - (abiertos / total)) * 100, 2) if total > 0 else 0

    def promedio_diario(self, periodo_dias=30):
        return round(self.total_defectos(periodo_dias) / periodo_dias, 2)

    def severidad_alta(self, periodo_dias=30):
        return self.defectos_criticos(periodo_dias)

    def defectos_abiertos(self):
        return len(self.df[self.df['estado'] == 'Abierto'])

    def indicadores(self):
        return {
            'cobertura_80_ejemplo': self.cobertura_codigo(1000, 850),
            'total_defectos_30d': self.total_defectos(30),
            'defectos_criticos_30d': self.defectos_criticos(30),
            'tasa_resolucion_pct': self.tasa_resolucion(),
            'promedio_diario_30d': self.promedio_diario(30),
            'severidad_alta_30d': self.severidad_alta(30),
            'defectos_abiertos': self.defectos_abiertos(),
            'periodo_analizado_dias': 30
        }

if __name__ == '__main__':
    sm = SistemaMetricas()
    ind = sm.indicadores()
    print('\nIndicadores de sistema_metricas.py')
    for k, v in ind.items():
        print(f"{k}: {v}")
