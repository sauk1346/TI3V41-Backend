# TI3V41 - Programación Backend

Repositorio de ejercicios y actividades realizadas durante el curso de Programación Backend en INACAP.

## 📋 Descripción

Este repositorio contiene todos los ejercicios, prácticas y proyectos desarrollados durante las clases del ramo **TI3V41 - Programación Backend**. El curso aborda el desarrollo de aplicaciones web del lado del servidor, implementación de APIs REST y gestión de bases de datos.


## 📖 Apuntes de Clase

Los apuntes detallados del curso están disponibles en:

**[📝 Ver Apuntes Completos](https://saukcode.cl/inacap/ti3v41)**

## 🛠️ Tecnologías Utilizadas

- **Python** - Lenguaje de programación principal
- **Django** - Framework web de alto nivel
- **Django REST Framework** - Desarrollo de APIs RESTful
- **SQLite/PostgreSQL** - Gestión de bases de datos

## 📁 Estructura del Repositorio
```
TI3V41-Backend/
│
├── clase_01/          # Introducción a Django
├── clase_02/          # Páginas Dinámicas
├── clase_03/          # Templates
├── clase_04/          # Recursos Estáticos
├── clase_05/          # Modelos
├── clase_06/          # (Proyecto Tienda) Inicio - Módulo Admin
├── clase_07/          # (Proyecto Tienda) Vistas genéricas de lista
├── clase_08/          # (Proyecto Tienda) Vistas genéricas de detalle
├── clase_09/          # (Proyecto Tienda) Imágenes
├── clase_10/          # (Proyecto Tienda) Vistas genéricas de edición
├── clase_11/          # (Proyecto Tienda) Formularios
├── clase_12/          # (Proyecto Tienda) Correo Contacto
├── clase_13/          # ~~Suspensión Clases~~
├── clase_14/          # (Proyecto Tienda) Búsquedas
├── clase_15/          # (DRF) Introducción APIs
├── clase_16/          # (DRF) Creación de APIs
├── clase_17/          # (DRF) Autenticación
└── clase_18/          # (DRF) Autenticación - Registro
```

## 🚀 Instalación y Configuración

### Requisitos Previos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)

### Pasos de Instalación

1. Clonar el repositorio:
```bash
git clone https://github.com/sauk1346/TI3V41-Backend.git
cd TI3V41-Backend
```

2. Crear y activar entorno virtual:
```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

3. Instalar dependencias:
```bash
pip install -r requirements.txt
```

4. Aplicar migraciones:
```bash
python manage.py migrate
```

5. Ejecutar servidor de desarrollo:
```bash
python manage.py runserver
```

## 📚 Contenidos del Curso

- Tecnologías del lado del servidor
- Framework back end
- API restful con integración a base de datos