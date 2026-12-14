// Pipeline de Integración Continua – SaludDigital_2026
// Configurado para Jenkins en Windows (bat). En Linux, reemplazar "bat" por "sh"
// y "venv\\Scripts\\python" por "venv/bin/python".
pipeline {
    agent any

    environment {
        PYTHONIOENCODING = 'utf-8'
        PYTHONUTF8 = '1'
    }

    stages {
        stage('1. Checkout') {
            steps {
                checkout scm
                echo 'Código descargado desde GitHub'
            }
        }

        stage('2. Entorno virtual') {
            steps {
                // Python del usuario (el comando "python" del PATH de Jenkins apunta a la Microsoft Store)
                bat '''
                set "PY=%LOCALAPPDATA%\\Python\\pythoncore-3.15-64\\python.exe"
                if not exist "%PY%" set "PY=py"
                "%PY%" --version
                "%PY%" -m venv venv
                '''
                bat 'venv\\Scripts\\python -m pip install --upgrade pip'
                bat 'venv\\Scripts\\python -m pip install -r requirements.txt'
                bat 'venv\\Scripts\\python -m ipykernel install --user --name python3'
            }
        }

        stage('3. Validar estructura') {
            steps {
                bat '''
                for %%d in (data database reports ci git scripts) do (
                    if not exist %%d ( echo Falta la carpeta %%d & exit /b 1 ) else ( echo OK carpeta %%d )
                )
                if not exist scripts\\4_Proceso_ETL.ipynb exit /b 1
                '''
            }
        }

        stage('4. Ejecutar flujo (ETL + MongoDB + Reportes)') {
            steps {
                bat 'venv\\Scripts\\python main.py'
            }
        }

        stage('5. Validar resultados') {
            steps {
                bat '''
                venv\\Scripts\\python -c "import pandas as pd; df = pd.read_csv('database/pacientes_clean.csv'); assert len(df) > 0; assert df.isna().sum().sum() == 0; assert df['id_paciente'].is_unique; print('Registros limpios:', len(df))"
                if not exist reports\\pacientes_atendidos_por_servicio.png exit /b 1
                if not exist reports\\promedio_de_montos_por_distrito.png exit /b 1
                echo Reportes generados correctamente
                '''
            }
        }
    }

    post {
        success {
            archiveArtifacts artifacts: 'database/*.csv, reports/*', fingerprint: true
            echo '✔ Pipeline completado con éxito'
        }
        failure {
            echo '✖ El pipeline falló. Revisar la consola.'
        }
    }
}
