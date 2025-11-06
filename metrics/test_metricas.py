from metricas import MetricasTesting

def main():
    # Inicializar sistema de métricas
    metricas = MetricasTesting('dataset_defectos.csv')
    
    # Generar reporte completo
    reporte = metricas.generar_reporte()
    
    # Imprimir resultados
    print("\n=== REPORTE DE MÉTRICAS DE TESTING ===")
    print(f"Fecha: {reporte['fecha_reporte']}")
    print("\n1. COBERTURA DE CÓDIGO")
    print(f"Porcentaje: {reporte['cobertura']['cobertura_porcentaje']}%")
    print(f"Estado: {reporte['cobertura']['estado']}")
    
    print("\n2. ANÁLISIS DE TENDENCIA")
    print(f"Tendencia: {reporte['tendencia']['tendencia']}")
    print(f"Total defectos: {reporte['tendencia']['total_defectos']}")
    print(f"Promedio diario: {reporte['tendencia']['promedio_diario']}")
    print(f"Defectos severidad alta: {reporte['tendencia']['severidad_alta']}")
    
    print("\n3. CRITERIOS DE SALIDA")
    criterios = reporte['criterios_salida']['criterios']
    for criterio, estado in criterios.items():
        print(f"{criterio}: {'✓' if estado else '✗'}")
    
    print(f"\nEstado general: {reporte['estado_general']}")

if __name__ == "__main__":
    main()