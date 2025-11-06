import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from tabulate import tabulate
from colorama import Fore, Back, Style, init
import os
from metricas import MetricasTesting

class Dashboard:
    def __init__(self):
        self.metricas = MetricasTesting('dataset_defectos.csv')
        init(autoreset=True)  # Inicializar colorama
        
    def generar_grafico_tendencia(self, save_path='tendencia.png'):
        """Genera gráfico de tendencia de defectos."""
        df = pd.read_csv('dataset_defectos.csv')
        df['fecha'] = pd.to_datetime(df['fecha'])
        
        # Agrupar por fecha
        defectos_diarios = df.groupby('fecha').size().reset_index(name='cantidad')
        
        plt.figure(figsize=(12, 6))
        plt.plot(defectos_diarios['fecha'], defectos_diarios['cantidad'], marker='o')
        plt.title('Tendencia de Defectos')
        plt.xlabel('Fecha')
        plt.ylabel('Cantidad de Defectos')
        plt.grid(True)
        plt.xticks(rotation=45)
        plt.tight_layout()
        
        plt.savefig(save_path)
        plt.close()
        
    def generar_grafico_severidad(self, save_path='severidad.png'):
        """Genera gráfico de distribución de severidad."""
        df = pd.read_csv('dataset_defectos.csv')
        
        severidad_counts = df['severidad'].value_counts()
        
        plt.figure(figsize=(8, 8))
        plt.pie(severidad_counts.values, labels=severidad_counts.index, autopct='%1.1f%%')
        plt.title('Distribución de Severidad de Defectos')
        plt.axis('equal')
        
        plt.savefig(save_path)
        plt.close()
        
    def generar_semaforo(self, valor, umbral_verde, umbral_amarillo):
        """Genera un semáforo basado en umbrales."""
        if valor >= umbral_verde:
            return Fore.GREEN + "●" + Style.RESET_ALL
        elif valor >= umbral_amarillo:
            return Fore.YELLOW + "●" + Style.RESET_ALL
        else:
            return Fore.RED + "●" + Style.RESET_ALL
        
    def mostrar_dashboard_consola(self):
        """Muestra el dashboard en la consola usando tabulate y colorama."""
        reporte = self.metricas.generar_reporte()
        
        # Cabecera
        print("\n" + "="*50)
        print(f"{Fore.CYAN}DASHBOARD DE MÉTRICAS DE TESTING{Style.RESET_ALL}")
        print("="*50)
        
        # Métricas principales
        metricas_principales = [
            ["Cobertura de Código", 
             f"{reporte['cobertura']['cobertura_porcentaje']}%",
             self.generar_semaforo(reporte['cobertura']['cobertura_porcentaje'], 80, 60)],
            ["Total Defectos", 
             reporte['tendencia']['total_defectos'],
             self.generar_semaforo(10 - reporte['tendencia']['total_defectos'], 7, 3)],
            ["Defectos Críticos", 
             reporte['tendencia']['severidad_alta'],
             self.generar_semaforo(5 - reporte['tendencia']['severidad_alta'], 3, 1)]
        ]
        
        print("\nMÉTRICAS PRINCIPALES")
        print(tabulate(metricas_principales, headers=["Métrica", "Valor", "Estado"], tablefmt="grid"))
        
        # Criterios de salida
        criterios = reporte['criterios_salida']['criterios']
        criterios_tabla = [[k, "✓" if v else "✗"] for k, v in criterios.items()]
        
        print("\nCRITERIOS DE SALIDA")
        print(tabulate(criterios_tabla, headers=["Criterio", "Cumple"], tablefmt="grid"))
        
        # Estado general
        print("\nESTADO GENERAL")
        estado_color = Fore.GREEN if reporte['estado_general'] == "APROBADO" else Fore.RED
        print(f"Estado: {estado_color}{reporte['estado_general']}{Style.RESET_ALL}")
        
    def generar_dashboard_html(self):
        """Genera un dashboard en formato HTML con gráficos."""
        # Generar gráficos
        self.generar_grafico_tendencia('tendencia.png')
        self.generar_grafico_severidad('severidad.png')
        
        reporte = self.metricas.generar_reporte()
        
        # Crear HTML
        html = f"""
        <html>
        <head>
            <title>Dashboard de Métricas de Testing</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 20px; }}
                .container {{ max-width: 1200px; margin: 0 auto; }}
                .metric {{ padding: 20px; margin: 10px; background-color: #f5f5f5; border-radius: 5px; }}
                .charts {{ display: flex; justify-content: space-between; margin-top: 20px; }}
                .chart {{ width: 48%; }}
                .status-good {{ color: green; }}
                .status-bad {{ color: red; }}
            </style>
        </head>
        <body>
            <div class="container">
                <h1>Dashboard de Métricas de Testing</h1>
                
                <div class="metric">
                    <h2>Métricas Principales</h2>
                    <p>Cobertura de Código: <span class="{'status-good' if reporte['cobertura']['cobertura_porcentaje'] >= 80 else 'status-bad'}">
                        {reporte['cobertura']['cobertura_porcentaje']}%</span></p>
                    <p>Total Defectos: {reporte['tendencia']['total_defectos']}</p>
                    <p>Defectos Críticos: {reporte['tendencia']['severidad_alta']}</p>
                </div>
                
                <div class="charts">
                    <div class="chart">
                        <h2>Tendencia de Defectos</h2>
                        <img src="tendencia.png" width="100%">
                    </div>
                    <div class="chart">
                        <h2>Distribución de Severidad</h2>
                        <img src="severidad.png" width="100%">
                    </div>
                </div>
                
                <div class="metric">
                    <h2>Estado General</h2>
                    <p>Estado: <span class="{'status-good' if reporte['estado_general'] == 'APROBADO' else 'status-bad'}">
                        {reporte['estado_general']}</span></p>
                </div>
            </div>
        </body>
        </html>
        """
        
        with open('dashboard.html', 'w') as f:
            f.write(html)
            
    def ejecutar(self, modo='consola'):
        """Ejecuta el dashboard en el modo especificado."""
        if modo == 'consola':
            self.mostrar_dashboard_consola()
        else:
            self.generar_dashboard_html()