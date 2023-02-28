from dash import Dash, dcc, html,Input, Output
import dash_bootstrap_components as dbc
import plotly.express as px
import pandas
import plotly.graph_objects as go
import streamlit as st

tab1, tab2, tab3 = st.tabs(["ยินดีต้อนรับ", "หน้าแรก", "ข้อมูล"])

with tab1:
    st.header("Hello Welcome :) ")
    st.image("paul.jpg",width=200 )


with tab2:
    st.header("หน้าแรก")


with tab3:
    st.header("ข้อมูล")
