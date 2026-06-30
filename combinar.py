from pathlib import Path

ROOT = Path(__file__).parent
SEPARADOR = "=" * 100


def combinar(salida, archivos):
    with open(ROOT / salida, "w", encoding="utf-8") as out:
        for archivo in sorted(archivos):
            out.write(f"{SEPARADOR}\n")
            out.write(f"FILE: {archivo.relative_to(ROOT)}\n")
            out.write(f"{SEPARADOR}\n\n")

            out.write(archivo.read_text(encoding="utf-8"))

            out.write("\n\n")


# ---------------------------------------------------------------------
# 1. ROOT + AGENTS
# ---------------------------------------------------------------------

archivos = []

# Todos los .md de la raíz
archivos.extend(ROOT.glob("*.md"))

# Todos los .md de AGENTS
agents = ROOT / "AGENTS"
if agents.exists():
    archivos.extend(agents.rglob("*.md"))

combinar("01_ROOT_AGENTS.md", archivos)


# ---------------------------------------------------------------------
# 2. OUTPUTS
# ---------------------------------------------------------------------

ruta = ROOT / "OUTPUTS"
if ruta.exists():
    combinar("02_OUTPUTS.md", ruta.rglob("*.md"))


# ---------------------------------------------------------------------
# 3. POLICIES
# ---------------------------------------------------------------------

ruta = ROOT / "POLICIES"
if ruta.exists():
    combinar("03_POLICIES.md", ruta.rglob("*.md"))


# ---------------------------------------------------------------------
# 4. SKILLS
# ---------------------------------------------------------------------

ruta = ROOT / "SKILLS"
if ruta.exists():
    combinar("04_SKILLS.md", ruta.rglob("*.md"))


# ---------------------------------------------------------------------
# 5. TEMPLATES
# ---------------------------------------------------------------------

ruta = ROOT / "TEMPLATES"
if ruta.exists():
    combinar("05_TEMPLATES.md", ruta.rglob("*.md"))

print("Archivos generados correctamente.")