# Guess Code - Solucionador Genético

Este proyecto implementa un juego tipo Mastermind donde una Inteligencia Artificial (Algoritmo Genético) intenta adivinar un código secreto definido por el usuario.

## Requisitos

Asegúrate de tener instalado Python 3.7(preferentemente 3.10)
instalando librerías
```bash
pip install -r requirements.txt
```

## Ejecución

Para iniciar la aplicación, ejecuta el siguiente comando en tu terminal dentro de la carpeta del proyecto:

```bash
streamlit run app.py
```

## Estructura del Proyecto

*   `app.py`: Interfaz gráfica construida con Streamlit.
*   `logic.py`: Lógica del Algoritmo Genético (independiente de la UI).

## Cómo Jugar

1.  **Configura**: Ajusta el tamaño de la población y la tasa de mutación en el menú lateral.
2.  **Define**: Elige los **9** colores/números de tu código secreto, o usa el botón "Generar Código Aleatorio".
3.  **Ejecuta**: Presiona "Ejecutar Metaheurística" y observa cómo la IA evoluciona para encontrar tu código.
