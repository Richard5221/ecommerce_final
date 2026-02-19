# 📖 MANUAL COMPLETO: GITHUB + GIT

Guía paso a paso para subir tu proyecto a GitHub y mantenerlo actualizado.

---

## PARTE 1: CONFIGURACIÓN INICIAL DE GIT

### Paso 1: Instalar Git

#### Windows:
Descargar desde: https://git-scm.com/download/win

Ejecutar el instalador y seguir los pasos por defecto.

#### Linux (Ubuntu/Debian):
```bash
sudo apt-get install git
```

#### Mac:
```bash
brew install git
```

### Paso 2: Configurar Git Localmente

```powershell
# Dentro de PowerShell (cualquier carpeta)

# Configurar tu nombre
git config --global user.name "Tu Nombre"

# Configurar tu email
git config --global user.email "tu.email@gmail.com"

# Verificar configuración
git config --list
```

**Nota:** La configuración con `--global` se aplica a todos tus proyectos.

---

## PARTE 2: CREAR REPOSITORIO EN GITHUB

### Paso 1: Crear Cuenta en GitHub

1. Ve a https://github.com
2. Sign Up (Registrarse)
3. Completa los datos
4. Verifica tu email

### Paso 2: Crear Nuevo Repositorio

1. Inicia sesión en GitHub
2. Presiona el `+` en la esquina superior derecha
3. Selecciona **New repository**
4. Completa los datos:

| Campo | Ejemplo |
|-------|---------|
| Repository name | `convertidordeImagenes` |
| Description | `Aplicación para convertir imágenes, PDF y descargar YouTube` |
| Public/Private | **Public** (visible para todos) |
| .gitignore | Elegir **Python** |
| License | Elegir **MIT** |

5. Presiona **Create repository**

### Resultado:
GitHub te mostrará la URL de tu repositorio:
```
https://github.com/TU_USUARIO/convertidordeImagenes.git
```

Cópiala y guárdala.

---

## PARTE 3: SUBIR PROYECTO LOCAL A GITHUB

### Opción A: Proyecto NUEVO (Nunca subido)

```powershell
# 1. Navegar a tu proyecto
cd C:\Users\Richard_pc\Documents\Pega\SOFCOM\Aplicaciones\convertidordeImagenes

# 2. Inicializar git (si no está hecho)
git init

# 3. Agregar todos los archivos
git add .

# 4. Crear primer commit
git commit -m "Inicialización del proyecto"

# 5. Cambiar rama a 'main' (si está en 'master')
git branch -M main

# 6. Conectar con GitHub
git remote add origin https://github.com/TU_USUARIO/convertidordeImagenes.git

# 7. Subir al repositorio
git push -u origin main
```

### Opción B: Proyecto YA iniciado con Git

```powershell
# 1. Navegar a tu proyecto
cd C:\Users\Richard_pc\Documents\Pega\SOFCOM\Aplicaciones\convertidordeImagenes

# 2. Ver estado
git status

# 3. Agregar NEW archivos (si hay cambios)
git add .

# 4. Hacer commit
git commit -m "Primera versión - Todas las features implementadas"

# 5. Conectar con GitHub (si no está conectado)
git remote add origin https://github.com/TU_USUARIO/convertidordeImagenes.git

# 6. Subir
git push -u origin main
```

---

## PARTE 4: WORKFLOW PARA CAMBIOS Y ACTUALIZACIONES

### Flujo Normal de Trabajo

```
1. Modificas archivos
   ↓
2. Haces commit
   ↓
3. Haces push a GitHub
```

### Paso a Paso: Subir Cambios

```powershell
# 1. Ver qué cambió
git status

# OUTPUT ESPERADO:
# On branch main
# Changes not staged for commit:
#   modified:   multitool/ui/tab_youtube.py
#   modified:   README.md

# 2. Agregar cambios
git add .

# 3. Crear commit (IMPORTANTE: mensaje descriptivo)
git commit -m "Mejora: Agregada tabla de historial en YouTube"

# 4. Subir a GitHub
git push

# ¡LISTO! Los cambios están en GitHub
```

### Ejemplo de Mensajes de Commit BUENOS:

```
✅ BUENOS:
git commit -m "Feat: Agregar tabla de historial en todos los tabs"
git commit -m "Fix: Corregir conversión m4a solo último archivo"
git commit -m "Docs: Actualizar README con instrucciones GitHub"
git commit -m "Refactor: Eliminar duplicación de métodos"

❌ MALOS:
git commit -m "cambios"
git commit -m "arreglado"
git commit -m "fix bug"
```

---

## PARTE 5: ACTUALIZAR PROYECTO DESDE GITHUB

Si trabajas desde otra PC o alguien contribuye:

```powershell
# 1. Descargar cambios
git pull

# 2. Verificar que todo está actualizado
git status

# OUTPUT: "Your branch is up to date with 'origin/main'"
```

---

## PARTE 6: CASOS TÍPICOS Y SOLUCIONES

### Caso 1: Olvidé agregar un archivo al commit

```powershell
# 1. Agregar el archivo faltante
git add archivo_faltante.py

# 2. Hacer commit corrigiendo el anterior (SIN crear uno nuevo)
git commit --amend --no-edit

# 3. Subir
git push --force-with-lease
```

### Caso 2: Quiero ver el historial de commits

```powershell
# Ver últimos 5 commits
git log -5

# Ver en línea (más visual)
git log --oneline -10

# Ver solo cambios de un archivo
git log -- archivo.py
```

### Caso 3: Revertir un cambio accidental

```powershell
# Ver qué cambió en un archivo
git diff archivo.py

# Descartar cambios en un archivo (NO hecho commit)
git checkout arquivo.py

# O revertir el último commit (CUIDADO)
git reset --soft HEAD~1
```

### Caso 4: He hecho cambios pero no quiero subirlos todavía

```powershell
# Guardar cambios temporalmente (stash)
git stash

# Hacer otros cambios y commits...

# Recuperar los cambios guardados
git stash pop
```

### Caso 5: Quiero ver qué cambió antes de hacer commit

```powershell
# Ver diferencias
git diff

# Ver diferencias en un archivo específico
git diff archivo.py
```

---

## PARTE 7: RAMIFICACIÓN (BRANCHES) - AVANZADO

### Para trabajo avanzado con equipos:

```powershell
# Ver ramas existentes
git branch

# Crear nueva rama para una feature
git checkout -b feature/nueva-feature

# Hacer cambios y commits en esta rama...
git add .
git commit -m "Implementar nueva feature"

# Cambiar a rama main
git checkout main

# Descargar cambios remotos
git pull

# Fusionar feature a main
git merge feature/nueva-feature

# Subir a GitHub
git push

# (Opcional) Eliminar rama local
git branch -d feature/nueva-feature
```

---

## PARTE 8: CHECKLIST - WORKFLOW SEMANAL

Use este checklist para mantener tu proyecto:

```
[ ] Lunes:
    - Ver cambios pendientes: git status
    - Agregar cambios: git add .
    - Hacer commit: git commit -m "..."
    - Subir: git push

[ ] Entre semana:
    - Hacer más commits conforme cambias
    - Ej: git add . && git commit -m "Fix: ..." && git push

[ ] Viernes:
    - Revisar que todo esté subido: git status
    - Ver historial: git log --oneline
    - Actualizar README si es necesario
    - Hacer push final: git push

[ ] Tests:
    - Antes de hacer commit, verifica: pytest tests/
    - Solo commit código que pasa tests
```

---

## PARTE 9: INTEGRACION CONTINUA (BONUS)

### Agregar GitHub Actions (CI/CD)

Crea archivo: `.github/workflows/tests.yml`

```yaml
name: Python Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: 3.10
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
        pip install pytest
    - name: Run tests
      run: pytest tests/
```

Esto ejecutará tests automáticamente en cada push.

---

## PARTE 10: COMANDOS RÁPIDOS - REFERENCIA

```powershell
# VER ESTADO
git status                              # Ver cambios
git log --oneline -5                    # Ver últimos 5 commits
git diff                                # Ver diferencias

# AGREGAR Y HACER COMMIT
git add .                               # Agregar TODOS los cambios
git add archivo.py                      # Agregar archivo específico
git commit -m "mensaje"                 # Crear commit
git push                                # Subir a GitHub
git pull                                # Descargar de GitHub

# HISTORIAL
git log                                 # Ver historial completo
git log --oneline                       # Ver historial corto
git log --graph --all                   # Ver gráfica de ramas

# DESHACER
git revert HEAD                         # Revertir último commit
git reset --soft HEAD~1                 # Deshacer último commit (guardar cambios)
git checkout archivo.py                 # Descartar cambios en archivo

# RAMAS
git branch                              # Ver ramas
git branch feature/nuevo                # Crear rama
git checkout feature/nuevo              # Cambiar a rama
git merge feature/nuevo                 # Fusionar rama
```

---

## PARTE 11: CONFIGURACIÓN AVANZADA DE GITHUB

### Configurar GitHub Pages (Mostrar proyecto en web)

1. Ve a Settings de tu repositorio
2. Baja a "Pages"
3. Source: Deploy from a branch
4. Branch: main / root
5. Save

Tu proyecto estará en: `https://tu-usuario.github.io/convertidordeImagenes`

### Configurar Protección de Rama Main

1. Settings → Branches
2. Add rule
3. Branch name pattern: main
4. Requerir pull requests antes de merge
5. Requerir aprovación antes de merge

---

## PARTE 12: TROUBLESHOOTING

### Error: "fatal: not a git repository"
```powershell
# Solución: Inicializar git
git init
```

### Error: "Permission denied"
```powershell
# Solución: Configurar SSH o generar token
# Ve a: GitHub → Settings → Developer settings → Personal access tokens
# Generar nuevo token con permisos: repo
```

### Error: "Your branch is ahead of 'origin/main' by X commits"
```powershell
# Solución: Subir cambios
git push
```

### Error: "merge conflict"
```powershell
# Solución: Ver archivos en conflicto
git status

# Editar manualmente los archivos
# Luego agregar y hacer commit
git add .
git commit -m "Resolver conflictos de merge"
```

---

## RESUMEN RÁPIDO

**Para subir por PRIMERA VEZ:**
```powershell
cd tu-proyecto
git init
git add .
git commit -m "Inicial"
git branch -M main
git remote add origin https://github.com/usuario/repo.git
git push -u origin main
```

**Para ACTUALIZAR (cada cambio):**
```powershell
git add .
git commit -m "Descripción del cambio"
git push
```

**Para DESCARGAR cambios:**
```powershell
git pull
```

---

## LINKS ÚTILES

- GitHub Docs: https://docs.github.com
- Git - Official: https://git-scm.com
- GitHub Guides: https://guides.github.com
- Git Cheatsheet: https://github.github.com/training-kit/downloads/github-git-cheat-sheet.pdf

---

¡ÉXITO CON TU PROYECTO EN GITHUB! 🚀
