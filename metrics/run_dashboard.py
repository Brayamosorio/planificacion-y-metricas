from dashboard import Dashboard
import sys

def main():
    # Crear instancia del dashboard
    dashboard = Dashboard()
    
    # Determinar modo de visualización
    modo = sys.argv[1] if len(sys.argv) > 1 else 'consola'
    
    # Ejecutar dashboard
    dashboard.ejecutar(modo)
    
    if modo != 'consola':
        print(f"Dashboard HTML generado como 'dashboard.html'")

if __name__ == "__main__":
    main()