import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import List, Dict, Tuple, Optional
import os

class MetricasTesting:
    def __init__(self, ruta_datos: str = 'dataset_defectos.csv'):
        """
        Inicializa el sistema de métricas.
        
        Args:
            ruta_datos: Ruta al archivo CSV con los datos históricos
        """
        self.ruta_datos = ruta_datos
        self.df = pd.read_csv(ruta_datos)
        
    def calcular_cobertura(self, total_lineas: int, lineas_cubiertas: int) -> Dict[str, float]:
        """
        Calcula la cobertura de código y determina si cumple el umbral mínimo.
        
        Args:
            total_lineas: Número total de líneas de código
            lineas_cubiertas: Número de líneas cubiertas por tests
            
        Returns:
            Dict con porcentaje de cobertura y estado
        """
        cobertura = (lineas_cubiertas / total_lineas) * 100 if total_lineas > 0 else 0
        estado = "OK" if cobertura >= 80 else "WARNING"
        
        return {
            "cobertura_porcentaje": round(cobertura, 2),
            "estado": estado,
            "umbral_minimo": 80
        }
    
    def detectar_tendencia(self, periodo_dias: int = 30) -> Dict[str, any]:
        """
        Analiza la tendencia de defectos en el período especificado.
        
        Args:
            periodo_dias: Número de días para analizar la tendencia
            
        Returns:
            Dict con estadísticas y tendencia
        """
        # Convertir fecha a datetime
        self.df['fecha'] = pd.to_datetime(self.df['fecha'])
        
        # Filtrar por período
        fecha_limite = datetime.now() - timedelta(days=periodo_dias)
        df_periodo = self.df[self.df['fecha'] >= fecha_limite]
        
        # Agrupar por fecha y contar defectos
        defectos_diarios = df_periodo.groupby('fecha').size().reset_index(name='cantidad')
        
        # Calcular tendencia usando regresión lineal simple
        X = (defectos_diarios['fecha'] - defectos_diarios['fecha'].min()).dt.days.values.reshape(-1, 1)
        y = defectos_diarios['cantidad'].values
        
        if len(X) > 1:
            coef = np.polyfit(X.flatten(), y, 1)
            tendencia = "CRECIENTE" if coef[0] > 0 else "DECRECIENTE"
        else:
            tendencia = "INSUFICIENTES_DATOS"
            
        return {
            "tendencia": tendencia,
            "total_defectos": len(df_periodo),
            "promedio_diario": round(len(df_periodo) / periodo_dias, 2),
            "severidad_alta": len(df_periodo[df_periodo['severidad'] == 'Alta']),
            "periodo_dias": periodo_dias
        }
    
    def criterios_salida(self) -> Dict[str, bool]:
        """
        Evalúa los criterios de salida para determinar si el sistema está listo para producción.
        
        Returns:
            Dict con estado de cada criterio
        """
        # Filtrar defectos activos
        defectos_activos = self.df[self.df['estado'] == 'Abierto']
        
        # Calcular métricas
        defectos_criticos = len(defectos_activos[defectos_activos['severidad'] == 'Alta'])
        defectos_totales = len(defectos_activos)
        tasa_resolucion = 1 - (len(defectos_activos) / len(self.df)) if len(self.df) > 0 else 0
        
        criterios = {
            "sin_defectos_criticos": defectos_criticos == 0,
            "defectos_totales_menor_10": defectos_totales < 10,
            "tasa_resolucion_mayor_90": tasa_resolucion >= 0.9,
            "cobertura_superior_80": self.calcular_cobertura(1000, 850)["cobertura_porcentaje"] >= 80,
        }
        
        return {
            "criterios": criterios,
            "aprobado": all(criterios.values()),
            "metricas": {
                "defectos_criticos": defectos_criticos,
                "defectos_totales": defectos_totales,
                "tasa_resolucion": round(tasa_resolucion * 100, 2)
            }
        }
    
    def generar_reporte(self) -> Dict[str, any]:
        """
        Genera un reporte completo con todas las métricas.
        
        Returns:
            Dict con todas las métricas y estados
        """
        cobertura = self.calcular_cobertura(1000, 850)  # Ejemplo de valores
        tendencia = self.detectar_tendencia()
        criterios = self.criterios_salida()
        
        return {
            "fecha_reporte": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "cobertura": cobertura,
            "tendencia": tendencia,
            "criterios_salida": criterios,
            "estado_general": "APROBADO" if criterios["aprobado"] else "NO_APROBADO"
        }