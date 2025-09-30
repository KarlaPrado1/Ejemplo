import streamlit as st
import random

# Función para generar una ecuación de la forma ax + b = c
def generar_ecuacion():
    a = random.randint(1, 10)
    x = random.randint(-10, 10)
    b = random.randint(-10, 10)
    c = a * x + b
    return a, b, c, x

# Configurar el título
st.title("🧠 Resuelve la ecuación de primer grado")

# Estado de la sesión
if "a" not in st.session_state:
    st.session_state.a, st.session_state.b, st.session_state.c, st.session_state.respuesta_correcta = generar_ecuacion()
    st.session_state.mostrar_confeti = False

# Mostrar la ecuación
a, b, c = st.session_state.a, st.session_state.b, st.session_state.c
st.latex(f"{a}x + ({b}) = {c}")

# Campo para ingresar la respuesta
respuesta_usuario = st.number_input("Tu respuesta para x (solo enteros)", step=1, format="%d")

# Botón para verificar
if st.button("Verificar respuesta"):
    if respuesta_usuario == st.session_state.respuesta_correcta:
        st.success("¡Correcto! 🎉")
        st.session_state.mostrar_confeti = True
    else:
        st.error("❌ Respuesta incorrecta. Intenta otra vez.")

# Mostrar confeti si la respuesta es correcta
if st.session_state.mostrar_confeti:
    st.balloons()

# Botón para nueva ecuación
if st.button("Nueva ecuación"):
    st.session_state.a, st.session_state.b, st.session_state.c, st.session_state.respuesta_correcta = generar_ecuacion()
    st.session_state.mostrar_confeti = False
    st.experimental_rerun()
