import streamlit as st

st.title("App của Lục Minh Hữu")
st.header("Chào mừng bạn đến với ứng dụng đầu tiên!")
st.write("Tôi đã tạo thành công ứng dụng này trên Streamlit Cloud.")

name = st.text_input("Hãy nhập tên của bạn:")
if name:
    st.write(f"Chào mừng {name} đã ghé thă
