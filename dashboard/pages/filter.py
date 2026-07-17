import streamlit as st
import seaborn as sns
import plotly.express as px

st.title('Dashboard page')

st.header('This is a simple Titanic sataset Analysis Dashboard')

df=sns.load_dataset('titanic')
st.markdown(' `Original dataset`')
st.dataframe(df,use_container_width=True)
st.dataframe(df)

#Filtering datadet
st.sidebar.title('Filter Options')
st.sidebar.markdown('Select filter options')

gender=st.sidebar.multiselect(
    "Gender",
    options=df["sex"].unique(),
    default=df["sex"].unique() 
)
pclass=st.sidebar.multiselect(
    "Passenger Class",
    options=df["pclass"].unique(),
    default=df["pclass"].unique()
)

min_age,max_age=st.sidebar.slider(
    "Age",
    min_value=int(df["age"].min()),
    max_value=int(df["age"].max()),
    value=(int(df["age"].min()),int(df["age"].max()))

)

filtered_df=df[
    (df['sex'].isin(gender)) &
    (df['pclass'].isin(pclass)) &
    (df['age'] >= min_age) &
    (df['age'] <= max_age)
]

st.markdown('###  `Filtered Dataset`')
st.dataframe(filtered_df)

# Visualization
#age distribution
fig=px.histogram(filtered_df, x='age', nbins=60, title='Age Distribution')
st.plotly_chart(fig, use_container_width=True)


#pclass distribution
fig2=px.pie(filtered_df, names='pclass', title='Passenger Class Distribution',
            color_discrete_sequence=px.colors.qualitative.Bold_r)
st.plotly_chart(fig2)


fig3=px.scatter(filtered_df, x='age', y='fare', color='survived', title='Age vs Fare Scatter plot')
st.plotly_chart(fig3)
st.markdown(' <p style="color:red">This is a scatter plot with fare on x axis and age on y axis </p> ',
            unsafe_allow_html=True)


fig4=px.sunburst(df,path=['pclass','sex','survived'], title='Titanic Survival Hierarchical View')
st.plotly_chart(fig4)

#Filter alive,who,fare.embark_town
#Histogram survived by gender,scatter_matrix dimension['age','fare',sibsp',parch']

fig5=px.scatter_matrix(filtered_df, dimensions=['age','fare','sibsp','parch'], color='survived',
                        title='Scatter Matrix')
st.plotly_chart(fig5)

fig6=px.scatter(filtered_df, x='age', y='fare', color='survived', title='Age vs Fare Scatter plot with filter',
                    animation_frame='pclass')
st.plotly_chart(fig6)

fig7=px.box(filtered_df, x='pclass', y='age', color='survived',
             title='Age distribution by Passenger Class and Survival')
st.plotly_chart(fig7)

fig8=px.violin(filtered_df, x='pclass', y='age', color='survived',
                title='Age distribution by Passenger Class and Survival (Violin Plot)')
st.plotly_chart(fig8)

fig9=px.bar(filtered_df, x='pclass', y='fare', color='survived', title='Average Fare by Passenger Class and Survival',
                barmode='group', height=400)
st.plotly_chart(fig9)

#

fig11=px.density_heatmap(filtered_df, x='age', y='fare', z='survived', title='Age vs Fare Density Heatmap')
st.plotly_chart(fig11)

fig12=px.treemap(filtered_df, path=['pclass','sex','survived'], values='fare', title='Treemap of Fare by Passenger class')
st.plotly_chart(fig12)




#import plotly.graph_objects as go

#import plotly.express as px

fig13 = px.bar(
    filtered_df,
    x='pclass',
    y='fare',
    color='survived',
    title='Average Fare by Passenger Class and Survival'
)

fig13.show()   

