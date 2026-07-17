import streamlit as st
st.title('Home page')
st.markdown('## `welcome to my world`')
st.markdown('<h4 style="color: purple;text-align: center;">Beautiful flowers</h4>', unsafe_allow_html=True)
image_url='https://th.bing.com/th/id/OIP.n8yHqaWTHQRfZukftJbXXgHaEF?w=288&h=180&c=7&r=0&o=7&dpr=1.3&pid=1.7&rm=3'
st.html(f'<img src="{image_url}" alt="Beautiful flowers" style="display: block; margin-left: auto; margin-right: auto; width: 50%;">')
st.snow()

image_url2 ='https://tse4.mm.bing.net/th/id/OIP.uiis928nX9mpStHm1WCzdQHaE8?rs=1&pid=ImgDetMain&o=7&rm=3'
st.html(f'<img src="{image_url2}" alt="Beautiful river" style="display: block; margin-left: auto; margin-right: auto; width: 50%;">)')
st.balloons()

##
st.markdown('## `welcome to my world`')

st.markdown(
    """
    <style>
    .stApp {
        background-image: url("https://th.bing.com/th/id/OIP.n8yHqaWTHQRfZukftJbXXgHaEF");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }
    </style>
    """,
    unsafe_allow_html=True
)



# 
import streamlit as st
import pandas as pd
import numpy as np

st.write("Streamlit supports a wide range of data visualizations, including [Plotly, Altair, and Bokeh charts](https://docs.streamlit.io/develop/api-reference/charts). 📊 And with over 20 input widgets, you can easily make your data interactive!")

all_users = ["Alice", "Bob", "Charly"]
with st.container(border=True):
    users = st.multiselect("Users", all_users, default=all_users)
    rolling_average = st.toggle("Rolling average")

np.random.seed(42)
data = pd.DataFrame(np.random.randn(20, len(users)), columns=users)
if rolling_average:
    data = data.rolling(7).mean().dropna()

tab1, tab2 = st.tabs(["Chart", "Dataframe"])
tab1.line_chart(data, height=250)
tab2.dataframe(data, height=250, use_container_width=True)
#

import streamlit as st
import pandas as pd
import numpy as np

st.write("Got lots of data? Great! Streamlit can show [dataframes](https://docs.streamlit.io/develop/api-reference/data) with hundred thousands of rows, images, sparklines – and even supports editing! ✍️")

num_rows = st.slider("Number of rows", 1, 10000, 500)
np.random.seed(42)
data = []
for i in range(num_rows):
    data.append(
        {
            "Preview": f"https://picsum.photos/400/200?lock={i}",
            "Views": np.random.randint(0, 1000),
            "Active": np.random.choice([True, False]),
            "Category": np.random.choice(["🤖 LLM", "📊 Data", "⚙️ Tool"]),
            "Progress": np.random.randint(1, 100),
        }
    )
data = pd.DataFrame(data)

config = {
    "Preview": st.column_config.ImageColumn(),
    "Progress": st.column_config.ProgressColumn(),
}

if st.toggle("Enable editing"):
    edited_data = st.data_editor(data, column_config=config, use_container_width=True)
else:
    st.dataframe(data, column_config=config, use_container_width=True)

