
import streamlit as st
import pandas as pd
import plotly as px


st.title("Natdanai clinic")

st.write("this is instroduction to streamlit")
st.markdown("## code")
code = '''def hello():
    print("hello, Streamlit!")'''
  
show_btn = st.button("show code!")
if show_btn:
    st.code(code, language='python')

cols = st.columns(2)
with cols[0]:
    age_inp = st.number_input("input your age")
    st.markdown(f"your age is {age_inp}")

# st.markdown("# NLP task")
with cols[1]:
    text_input = st.text_input("input your text")
    word_tokenize = "|".join(text_input.split())
    st.markdown(f"{text_input}")
    st.markdown(f"{word_tokenize}")

df = pd.DataFrame({
    'first column': [1, 2, 3],
    'second column': [4, 5, 6]
})

st.dataframe(df)
show_plot_btn = st.button("show chart!")
if show_plot_btn:
    st.line_chart(df, x='first column', y='second column')

