import streamlit as st

st.title("Especialización en Python for Analytics")
st.sidebar.title("Parámetros")
st.write("Elaborado por: jdiego")

modulo = st.sidebar.selectbox("Seleccione un módulo", ["Listas", "Arreglos", "Funciones", "POO"])

if modulo == "Listas":
  st.write("Te encuentras en el módulo de Listas.")
  valor_inicial = st.number_input("Ingresa el valor inicial de tu Lista", value = 0) # Valor predeterminado es 0
  valor_final = st.number_input("Ingresa el valor final de tu Lista", value = 10) # Valor predeterminado es 10
  
  lista = list(range(valor_inicial, valor_final))
  
  st.write(lista)

elif modulo == "Arreglos":
  st.write("Te encuentras en el módulo de Arreglos.")
elif modulo == "Funciones":
  st.write("Te encuentras en el módulo de Funciones")
else:
  st.write("Te encuentras en el módulo de POO.")
