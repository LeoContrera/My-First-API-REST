# Listar recetas disponibles
default:
    @just --list

# Iniciar el servidor en modo desarrollo (recarga automática)
dev:
    uv run uvicorn main:app --reload --port 8000

# Verificar estilo y errores con ruff
lint:
    uv run ruff check .

# Formatear el código automáticamente
fmt:
    uv run ruff format .

# Lint + formato en un solo comando
check: lint fmt
