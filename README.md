# 🏥 Proyecto Big Data – Análisis de Pacientes, MongoDB y GitHub

## 📘 Descripción General

El proyecto simula un caso real del sector Salud (**Centro Médico Bienestar 2026**), desde la creación y depuración de datos hasta su almacenamiento en una base de datos NoSQL y su visualización analítica, aplicando buenas prácticas de versionamiento con GitHub e integración continua con Jenkins.

Flujo Big Data implementado:

```
Recolección (CSV) ──► Limpieza (ETL) ──► Almacenamiento (MongoDB) ──► Consulta ──► Visualización
   Fase 1-3              Fase 4               Fase 5                 Fase 5        Fase 6
```

## 🛠️ Tecnologías

| Herramienta | Uso |
|---|---|
| Python 3.10+ | Procesamiento y análisis de datos |
| Pandas, NumPy | Generación, limpieza y agregación de datos |
| Matplotlib | Visualización |
| MongoDB + PyMongo | Almacenamiento NoSQL |
| Visual Studio Code + Jupyter | Entorno de desarrollo |
| Git y GitHub | Control de versiones |
| Jenkins | Integración continua (CI) |

## 🗂️ Estructura del Proyecto

```bash
SaludDigital_2026/
│
├── data/
│   ├── pacientes.csv                      # 103 000 registros "sucios" (con nulos y duplicados)
│   └── base.csv                           # esquema / estructura base
│
├── database/
│   └── pacientes_clean.csv                # 98 000 registros limpios
│
├── reports/
│   ├── pacientes_atendidos_por_servicio.png
│   ├── distribución_por_sexo.png
│   ├── distribución_de_edades.png
│   ├── promedio_de_montos_por_distrito.png
│   └── promedio_de_montos_por_distrito.csv
│
├── ci/                                    # capturas de Jenkins (job_jenkins1..5.png)
├── git/                                   # capturas de los commits (1er..6to_commit.png)
├── mongodb/                               # capturas de MongoDB Compass y de la carga
│
├── scripts/
│   ├── 1_Crear_Carpetas.ipynb
│   ├── 2_Crear_Estructura.ipynb
│   ├── 3_Generar_Data_Pacientes.ipynb
│   ├── 4_Proceso_ETL.ipynb
│   ├── 5_Loading_MongoDB.ipynb
│   └── 6_Reportes.ipynb
│
├── main.py                                # orquestador del flujo completo
├── Jenkinsfile                            # pipeline de integración continua
├── requirements.txt
└── README.md
```

## ⚙️ Instalación y ejecución

```bash
# 1. Clonar el repositorio
git clone https://github.com/<tu-usuario>/SaludDigital_2026.git
cd SaludDigital_2026

# 2. Crear y activar el entorno virtual
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Linux / macOS

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Iniciar MongoDB (servicio local en localhost:27017)

# 5. Ejecutar todo el flujo
python main.py
```

También se puede abrir cada notebook de `/scripts` en VS Code y ejecutarlos en orden (1 → 6).

## 🔍 Fases del Proyecto

### 🧩 Fase 1 – Creación de carpetas (`1_Crear_Carpetas.ipynb`)
Crea las carpetas `data`, `database`, `reports`, `ci`, `git` y `scripts` en tiempo de ejecución con `os.makedirs` y `pathlib.Path`.

### 🧩 Fase 2 – Definición de esquema (`2_Crear_Estructura.ipynb`)
Genera `data/base.csv` con la estructura de los datos:

| Campo | Tipo | Ejemplo |
|---|---|---|
| id_paciente | texto | P001 |
| nombre | texto | Ana Torres |
| edad | entero | 34 |
| sexo | texto (F/M) | F |
| distrito | texto | Miraflores |
| servicio | texto | Odontología |
| fecha_atencion | fecha (YYYY-MM-DD) | 2024-11-15 |
| monto | decimal (S/) | 150 |

### 🧩 Fase 3 – Generación de datos aleatorios (`3_Generar_Data_Pacientes.ipynb`)
Genera **100 000 pacientes** simulados (12 distritos de Lima, 10 servicios, atenciones entre 2024 y 2025) con semilla fija para reproducibilidad. Para simular datos reales se introducen errores a propósito:

- Valores nulos: `NaN`, `NA`, `N/A`, `null` y celdas vacías (2 % a 5 % por columna)
- **3 000 registros duplicados** (total 103 000 filas)
- Texto inconsistente: `Femenino`, `masculino`, `f`, `  MIRAFLORES `, `ODONTOLOGÍA`
- Valores inválidos: edades `-5`, `150`, `999`, `treinta`; montos negativos, `0` o `S/ 150`
- Fechas en dos formatos: `YYYY-MM-DD` y `DD/MM/YYYY`

### 🧩 Fase 4 – ETL (`4_Proceso_ETL.ipynb`)
| Paso | Acción |
|---|---|
| Extracción | Lectura de `pacientes.csv` reconociendo `NA`, `N/A`, `null` y vacíos como nulos |
| Duplicados | Se eliminan 3 000 duplicados exactos y se valida que `id_paciente` sea único |
| Normalización | `strip()` de espacios, sexo unificado a `F`/`M`, distritos y servicios con formato uniforme |
| Validación de tipos | `edad` → entero (0–110), `monto` → decimal > 0 (se elimina el texto `S/`) |
| Fechas | Se unifican ambos formatos a `YYYY-MM-DD` |
| Nulos | `nombre` → "Desconocido"; `sexo`, `distrito`, `servicio` → "No registrado"; `edad` y `monto` → mediana de su servicio; filas sin fecha se eliminan |
| Carga | `database/pacientes_clean.csv` |

**Resultado:** 103 000 filas → **98 000 registros limpios** sin valores nulos.

### 🧩 Fase 5 – Carga en MongoDB (`5_Loading_MongoDB.ipynb`)
- Base de datos: **SaludDigital_2026**
- Colección: **pacientes**
- Inserción masiva con `insert_many` (98 000 documentos) e índice único sobre `id_paciente`
- Consultas de verificación: `find_one`, filtro (`Cardiología` y `edad > 60`) y agregación (`$group`) de pacientes y monto promedio por servicio

**Evidencias en MongoDB Compass** (carpeta `mongodb/`):

![Compass](mongodb/mongodb_1_compass.png)
![Carga desde el notebook](mongodb/mongodb_2_carga_notebook.png)
![Agregación por servicio](mongodb/mongodb_3_agregacion.png)

### 🧩 Fase 6 – Visualización (`6_Reportes.ipynb`)

**1. Pacientes atendidos por servicio**
![Pacientes por servicio](reports/pacientes_atendidos_por_servicio.png)

**2. Distribución por sexo**
![Distribución por sexo](reports/distribución_por_sexo.png)

**3. Distribución de edades**
![Distribución de edades](reports/distribución_de_edades.png)

**4. Promedio de montos por distrito**
![Montos por distrito](reports/promedio_de_montos_por_distrito.png)

## 🔁 Integración continua con Jenkins

El `Jenkinsfile` define el pipeline:

1. **Checkout** – descarga el código desde GitHub
2. **Entorno virtual** – crea `venv` e instala `requirements.txt`
3. **Validar estructura** – verifica que existan las carpetas y notebooks
4. **Ejecutar flujo** – corre `python main.py` (fases 1 a 6)
5. **Validar resultados** – comprueba que se generaron `pacientes_clean.csv` y los 4 reportes
6. **Archivar** – guarda los CSV y PNG como artefactos del build

## 📊 Resultados y Conclusiones

| Indicador | Valor |
|---|---|
| Registros procesados | 103 000 |
| Registros limpios | 98 000 |
| Ingreso total | S/ 14 327 683 |
| Monto promedio por atención | S/ 146.20 |
| Edad promedio | 35.7 años |

1. **Calidad de datos:** el 4.9 % de los registros crudos eran duplicados o no tenían fecha válida. El ETL es indispensable antes de cualquier análisis; con datos sin limpiar, el sexo aparecía con 13 valores distintos y los servicios con 25.
2. **Demanda por servicio:** *Medicina General* concentra el 21.6 % de las atenciones (21 176), seguida de Pediatría, Odontología y Laboratorio. Conviene reforzar el personal y los horarios de estos servicios.
3. **Ingresos por servicio:** Emergencia (S/ 302.78) y Cardiología (S/ 250.14) tienen el mayor ticket promedio, mientras que Medicina General genera ingresos por volumen con un ticket bajo (S/ 80.24).
4. **Perfil del paciente:** el 57.7 % son mujeres y la edad promedio es 35.7 años; existe un grupo importante de niños de 0 a 15 años (Pediatría). El pico en 40–45 años se debe en parte a la imputación de edades nulas con la mediana, algo que hay que tener en cuenta al interpretar el histograma.
5. **Distritos:** San Isidro (S/ 179.93) y Miraflores (S/ 172.95) tienen los montos promedio más altos, mientras que San Juan de Lurigancho es el distrito con **más pacientes** (12 247) pero con un monto promedio menor (S/ 124.74). Esto sugiere ofrecer paquetes accesibles o campañas en los distritos de mayor volumen.
6. **Herramientas:** MongoDB permitió almacenar y consultar ~100 000 documentos de forma flexible; Git/GitHub y Jenkins garantizan la trazabilidad y que el flujo completo se pueda reproducir automáticamente.

## 👨‍🏫 Autor

```bash
Proyecto desarrollado aplicando conceptos de Big Data, VS Code, Python, MongoDB y Jenkins.
Marlon Alejandria Gonzales
Fecha: 14.12.2026
```
