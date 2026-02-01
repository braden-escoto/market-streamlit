import streamlit as st
import pandas as pd

def calcular_subtotal(nombre_producto, precio_producto, cantidad_producto):
    subtotal = precio_producto * cantidad_producto

    nueva_fila = {
        "Producto": nombre_producto,
        "Precio": precio_producto,
        "Cantidad": cantidad_producto,
        "Subtotal": subtotal
    }

    st.session_state.table_data = pd.concat(
        [st.session_state.table_data, pd.DataFrame([nueva_fila])],
        ignore_index=True
    )

# Inicializar la tabla SOLO una vez y bien
if "table_data" not in st.session_state:
    st.session_state.table_data = pd.DataFrame(
        columns=["Producto", "Precio", "Cantidad", "Subtotal"]
    )

st.title("🛒 Supermercado Braden")

with st.form("producto_form"):
    producto_nombre = st.text_input("Ingrese el nombre del producto")
    producto_precio = st.number_input(
        "Ingrese el precio del producto", min_value=0.0
    )
    producto_cantidad = st.number_input(
        "Ingrese la cantidad de productos", min_value=1, step=1
    )

    subtotal_button = st.form_submit_button("Comprar producto")

if subtotal_button:
    calcular_subtotal(producto_nombre, producto_precio, int(producto_cantidad))

# Mostrar tabla sin errores
st.dataframe(st.session_state.table_data)

# Calcular total correctamente
if st.button("Calcular Total a Pagar"):
    total = st.session_state.table_data["Subtotal"].sum()

    st.subheader("💰 El precio Total")
    st.write(f"El precio total es: L. {total:.2f}")

