#punto de partida y configuración de la interaz
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import random
from logic import GeneticSolver

# Configuración de la página
st.set_page_config(
    page_title="Guess Code - IA Metaheurística",
    page_icon="🧬",
    layout="wide"
)

# Mapeo de colores/emojis para visualización
COLOR_MAP = {
    0: "⚪", # Vacío/Blanco
    1: "🔴", # Rojo
    2: "🔵", # Azul
    3: "🟢", # Verde
    4: "🟡", # Amarillo
    5: "🟣", # Morado
    6: "🟠", # Naranja
    7: "🟤", # Marrón
    8: "⚫"  # Negro
}

def visualizar_cromosoma(cromosoma):
    """Convierte una lista de números en una cadena de emojis."""
    return " ".join([COLOR_MAP.get(gen, "❓") for gen in cromosoma])

def set_random_code():
    """Establece valores aleatorios en los slots."""
    for i in range(9):
        st.session_state[f"slot_{i}"] = random.choice(list(COLOR_MAP.keys()))

def clear_code():
    """Limpia los slots a 0 (Vacío)."""
    for i in range(9):
        st.session_state[f"slot_{i}"] = 0
    # Limpiar resultados anteriores si existen
    if 'resultado_anterior' in st.session_state:
        del st.session_state['resultado_anterior']

def main():
    st.title("🧬 Guess Code: Solucionador Genético")
    st.markdown("""
    Este sistema utiliza un **Algoritmo Genético** para romper un código secreto definido por ti.
    El objetivo es encontrar la combinación exacta de colores en el menor número de generaciones.
    """)

    # Inicializar slots si no existen
    for i in range(9):
        if f"slot_{i}" not in st.session_state:
            st.session_state[f"slot_{i}"] = 0

    # --- Sidebar: Configuración ---
    st.sidebar.header("⚙️ Configuración del Algoritmo")
    
    pop_size = st.sidebar.slider(
        "Tamaño de Población",
        min_value=50,
        max_value=200,
        value=100,
        step=10,
        help="Número de individuos en cada generación."
    )
    
    mutation_rate = st.sidebar.slider(
        "Probabilidad de Mutación",
        min_value=0.0,
        max_value=1.0,
        value=0.1,
        step=0.05,
        help="Probabilidad de que un gen cambie aleatoriamente."
    )
    
    max_generations = 12
    st.sidebar.info(f"Límite de Generaciones: {max_generations}")
    
    st.sidebar.divider()
    
    # Botones de Acción Global
    col_rand, col_clear = st.sidebar.columns(2)
    with col_rand:
        if st.button("🎲 Aleatorio", help="Generar código secreto aleatorio"):
            set_random_code()
            st.rerun()
            
    with col_clear:
        if st.button("🗑️ Limpiar", help="Reiniciar código secreto"):
            clear_code()
            st.rerun()

    # --- Área de Juego: Definir Código Secreto ---
    st.subheader("🔐 Define el Código Secreto (9 Posiciones)")
    
    # Inputs para el código secreto
    opciones = list(COLOR_MAP.keys())
    format_func = lambda x: f"{x} {COLOR_MAP[x]}"
    
    cols = st.columns(9)
    current_code = []
    
    # Renderizar selectboxes vinculados al session_state
    for i, col in enumerate(cols):
        with col:
            val = st.selectbox(
                f"P{i+1}",
                options=opciones,
                format_func=format_func,
                key=f"slot_{i}"
            )
            current_code.append(val)
    
    st.markdown(f"**Tu Código Secreto:** {visualizar_cromosoma(current_code)}")

    # --- Ejecución ---
    if st.button("🚀 Ejecutar Metaheurística", type="primary"):
        with st.spinner("Evolucionando generaciones..."):
            solver = GeneticSolver(
                target=current_code,
                pop_size=pop_size,
                mutation_rate=mutation_rate,
                max_generations=max_generations
            )
            
            resultado = solver.resolver()
            st.session_state['resultado_anterior'] = resultado

    # --- Mostrar Resultados (Persistentes) ---
    if 'resultado_anterior' in st.session_state:
        resultado = st.session_state['resultado_anterior']
        st.divider()
        
        if resultado["exito"]:
            st.success(f"¡CÓDIGO ENCONTRADO en {resultado['generaciones_usadas']} generaciones! 🎉")
        else:
            st.error("No se encontró el código exacto en el límite de generaciones. 😔")
            st.write(f"Mejor aproximación: {visualizar_cromosoma(resultado['mejor_final'])}")

        # --- Visualización de Evolución ---
        col_res, col_graph = st.columns([1, 1])
        
        historial = resultado["historial"]
        df_historial = pd.DataFrame(historial)
        
        with col_res:
            st.subheader("📜 Historial de Evolución")
            for gen_data in historial:
                gen = gen_data["generacion"]
                mejor = gen_data["mejor_individuo"]
                fit = gen_data["fitness"]
                exactos = gen_data["exactos"]
                parciales = gen_data["parciales"]
                
                st.markdown(
                    f"**Gen {gen}:** {visualizar_cromosoma(mejor)} | "
                    f"Fit: `{fit}` (⚫{exactos} ⚪{parciales})"
                )

        with col_graph:
            st.subheader("📈 Progreso del Fitness")
            if not df_historial.empty:
                fig, ax = plt.subplots()
                ax.plot(df_historial["generacion"], df_historial["fitness"], marker='o', linestyle='-', color='b')
                ax.set_title("Mejor Fitness por Generación")
                ax.set_xlabel("Generación")
                ax.set_ylabel("Fitness")
                ax.grid(True)
                st.pyplot(fig)

if __name__ == "__main__":
    main()
