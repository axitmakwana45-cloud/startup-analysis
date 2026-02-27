import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
st.set_page_config(layout='wide',page_title='startup analysis')
df = pd.read_csv(r"startup.csv")
#########data type change
df['Date'] = df['Date'].str.replace("05/072018","05/07/2018")
df['Date'] = df['Date'].str.replace("01/07/015","01/07/2015")
df['Date'] = df['Date'].str.replace(".","/")
df['Date'] = df['Date'].str.replace("//","/")
df['Date'] = pd.to_datetime(df['Date'], format='mixed')
########################
df['year'] = df['Date'].dt.year
df['month'] = df['Date'].dt.month
############
def load_investor(invector):
    st.title(invector)
    df1 = df[df['investors'].str.contains(invector)].head()[['Date', 'startup', 'vertical', 'city','InvestmentnType', 'amount_cr']]
    st.subheader("most recent investments")
    st.dataframe(df1)
    st.write("0 indicates that the investment amount is private.")
    col1,col2 = st.columns(2)
    with col1:
        st.subheader("Biggest investment")
        df2 = df[df['investors'].str.contains(invector)].groupby("startup")['amount_cr'].sum().sort_values(ascending=False).head()
        fig, ax = plt.subplots()
        ax.bar(df2.index,df2.values)
        st.pyplot(fig)
        if 0 in list(df2.values):
            st.warning("No valid investment data to display")
            return
    with col2:
        df3 = df[df['investors'].str.contains(invector)].groupby('vertical')['amount_cr'].sum()
        st.subheader("sector invested in")
        fig1,ax1 = plt.subplots()
        ax1.pie(df3,labels=df3.index,autopct='%0.01f%%')
        st.pyplot(fig1)
    col3,col4 = st.columns(2)
    with col3:
        df3 = df[df['investors'].str.contains(invector)].groupby('InvestmentnType')['amount_cr'].sum()
        st.subheader("sector invested in")
        fig1,ax1 = plt.subplots()
        ax1.pie(df3,labels=df3.index,autopct='%0.01f%%')
        st.pyplot(fig1)
    with col4:
        df3 = df[df['investors'].str.contains(invector)].groupby('city')['amount_cr'].sum()
        st.subheader("sector invested in")
        fig1,ax1 = plt.subplots()
        ax1.pie(df3,labels=df3.index,autopct='%0.01f%%')
        st.pyplot(fig1)
    col5,col6 = st.columns(2)
    with col5:
        st.subheader("invesment per year")
        df_line = df[df['investors'].str.contains(invector)].groupby('year')['amount_cr'].sum()
        fig, ax = plt.subplots()
        ax.plot(df_line.index, df_line.values, marker='o')
        ax.set_xlabel("Year")
        ax.set_ylabel("Investment Amount")
        ax.set_title("Investment Trend")
        st.pyplot(fig)


def overall():
    st.title('overall analysis')
    col1,col2,col3,col4 = st.columns(4)
    total = round(df['amount_cr'].sum())
    max = df.groupby('startup')['amount_cr'].max().sort_values(ascending=False).head(1).values[0]
    avg = df.groupby('startup')['amount_cr'].sum().mean()
    num = df['startup'].nunique()
    with col1:
        st.metric('total',str(total) + " Cr")
    with col2:
        st.metric('max',str(max) + " Cr")
    with col3:
        st.metric('average',str(round(avg)) + " Cr")
    with col4:
        st.metric('number of startup',str(num))
    st.header('MOM graph')
    bt = st.selectbox('select MOM type',['number of starup','total amount'])
    bt1 = st.button("click")
    if bt1:
        if bt == "number of starup":
            temp_df = df.groupby(['year','month'])['startup'].count().reset_index()
            temp_df['x-axis'] = temp_df['year'].astype('str') + '-' + temp_df['month'].astype('str')
            df_ = temp_df[['startup','x-axis']]
            fig, ax = plt.subplots()
            ax.plot(df_['x-axis'], df_['startup'], marker='o')
            plt.xticks(rotation=90)   
            plt.tight_layout()        
            st.pyplot(fig) 
        else:
            temp_df = df.groupby(['year','month'])['amount_cr'].sum().reset_index()
            temp_df['x-axis'] = temp_df['year'].astype('str') + '-' + temp_df['month'].astype('str')
            df_ = temp_df[['amount_cr','x-axis']]
            fig, ax = plt.subplots()
            ax.plot(df_['x-axis'], df_['amount_cr'], marker='o')
            plt.xticks(rotation=90)   
            plt.tight_layout()        
            st.pyplot(fig)     


st.sidebar.title('Startup Funding Analsis')
option = st.sidebar.selectbox('select one',['overall analsis','startup','investor'])

if option == "overall analsis":
    overall()

elif option == 'startup':
    st.sidebar.selectbox('select startup',df['startup'].unique().tolist())
    bt1 = st.sidebar.button('find startup detail')
    st.title('startup analysis')
else:
    select = st.sidebar.selectbox('select startup',sorted(set(df['investors'].str.split(',').sum())))
    bt1 = st.sidebar.button('find investors detail')
    st.title('invector analysis')
    if bt1:
        load_investor(select)



