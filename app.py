import datetime
import streamlit as st
import pandas as pd
def registrar(Categoria, catalogo, producto, cantidad, precio):
    nueva_fila={
       "Categoria":categoria,
       "Catalogo":catalogo,
       "Producto":producto,
       "Cantidad":cantidad,
       "Precio":precio,
       "Subtotal": precio * cantidad 
    }
    st.session_state.table_data=pd.concat(
        [st.session_state.table_data,
         pd.DataFrame([nueva_fila])],
         ignore_index=True
    )

if "table_data" not in st.session_state:
    st.session_state.table_data = pd.DataFrame(
        columns=["Categoria","Catalogo","Producto","Cantidad", "Precio", "Subtotal"]
    )    

st.title("Tienda de Electrodomesticos ELECTRA -- Carlos Rodriguez")    

with st.form("producto_form"):
    categoria = st.selectbox(
    "Seleccione el Electrodomestico",
    ("Linea Blanca", "Muebles de Sala", "Muebles de Cuarto"),)
    catalogo = st.selectbox(
    "Seleccione el Electrodomestico",
    ("Refrigeradora", "Lavadora", "Microondas", "Licuadora", "Aire acondicionado", "Plancha", "Televisor", "Cafetera"),)
    producto=st.text_input("Ingrese su Nombre")
    cantidad=st.number_input("Ingrese la Cantidad")
    precio=st.number_input("Ingrese el Precio")

    subtotal_button=st.form_submit_button("Registrar Compra")

if subtotal_button:
    registrar(categoria, catalogo, producto, cantidad, precio)

st.dataframe(st.session_state.table_data)    



def imprimir(cliente_nom, cliente_rtn, fecha_registro):    
    st.badge("El cliente: " + cliente_nom, icon=":material/check:", color="blue")
    st.badge("con RTN: " + cliente_rtn, icon=":material/check:", color="blue")
    st.badge("en fecha: " + str(fecha_registro), icon=":material/check:", color="blue")
    subtotal=(st.session_state.table_data["Subtotal"]).sum()
    
    st.badge("Gasto: "+  str(subtotal), icon=":material/check:", color="blue")
    impuesto=(subtotal*0.15)
    total=(subtotal+impuesto)
    st.badge("El Impuesto es: " +str(impuesto), icon=":material/check:", color="yellow")
    st.badge("Su total a pagar es: " +str(total), icon=":material/check:", color="green") 

with st.form("factura_form"):
    cliente_nom=st.text_input("Ingrese el nombre del cliente")
    cliente_rtn=st.text_input("Ingrese el RTN del cliente")
    fecha_registro = st.date_input("Seleccione la fecha de compra", datetime.date(2026, 1, 1))
    imprimir_factura=st.form_submit_button("Imprimir Factura")


if imprimir_factura:
    imprimir(cliente_nom, cliente_rtn, fecha_registro) 
   