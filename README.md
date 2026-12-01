COMANDOS 
Clonar el repositorio:
- git clone https://github.com/andre-nyx/Back_End_apirestful_develovers.git
- cd Back_End_apirestful_develovers

Crear y activar el entorno virtual + instalar dependencias:
- python -m venv env
- .\env\Scripts\Activate.ps1
- pip install -r requirements.txt

Aplicar migraciones y levantar servidor:
- python manage.py migrate
- python manage.py runserver
