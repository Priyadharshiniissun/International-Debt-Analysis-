import streamlit as st
import pyodbc
import pandas as pd

conn = pyodbc.connect(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=VIKRAM\\SQLEXPRESS01;"
    "DATABASE=International_debt;"
    "Trusted_Connection=yes;"
)
cursor = conn.cursor()



st.markdown( "<h1 style='text-align: center;color: green;'>SQL Analytics</h1>",unsafe_allow_html=True)

st.set_page_config(
    page_title="SQL QUERIES",
    page_icon="📊",
    layout="wide")


st.write("Welcome")



Ques = st.selectbox("Select Query",["Retrieve all distinct country names from the dataset.", 
                                     "Count the total number of countries available.", 
                                     "Find the total number of indicators present.",
                                     "Display the first 10 records of the dataset.",
                                     "Calculate the total global debt.",
                                     "List all unique indicator names.",
                                     "Find the number of records for each country.",
                                     "Display all records where debt is greater than 1 billion USD.",
                                     "Find the minimum, maximum, and average debt values.",
                                     "Count total number of records in the dataset.",
                                     "Find the total debt for each country.",
                                     "Display the top 10 countries with the highest total debt",
                                     "Find the average debt per country.",
                                     "Calculate total debt for each indicator.",
                                     "Identify the indicator contributing the highest total debt.",
                                     "Find the country with the lowest total debt.",
                                     "Calculate total debt for each country and indicator combination.",
                                     "Count how many indicators each country has.",
                                     "Display countries whose total debt is above the global average.",
                                     "Rank countries based on total debt (highest to lowest).",
                                     "Find the top 5 indicators contributing most to global debt.",
                                     "Calculate percentage contribution of each country to total global debt.",
                                     "Identify the top 3 countries for each indicator based on debt.",
                                     "Find the difference between maximum and minimum debt for each country.",
                                     "Create a view for the top 10 countries with highest debt.",
                                     "Categorize countries into:High Debt,Medium Debt,Low Debt",
                                     "Use window functions to calculate cumulative debt per country.",
                                     "Find indicators where average debt is higher than overall average debt.",
                                     "Identify countries contributing more than 5% of global debt.",
                                     "Find the most dominant indicator (highest contribution) for each country."
                                    ])

if Ques == "Retrieve all distinct country names from the dataset.":
    st.subheader("Distinct Country Names")
    query = """SELECT DISTINCT Country_Name FROM Debt_data;"""
    result = pd.read_sql(query, conn)
    st.dataframe(result)
    
if Ques == "Count the total number of countries available.":
    st.subheader("Total Number of Countries")
    query = """SELECT COUNT(DISTINCT Country_Name) AS Total_Countries FROM Debt_data;"""
    result = pd.read_sql(query, conn)
    st.metric(label="No. of Countries =",value=result["Total_Countries"][0])
    
if Ques == "Find the total number of indicators present.":
    st.subheader("Total Number of Indicators")
    query = """SELECT COUNT(DISTINCT Indicator_Name) AS Total_Indicators FROM debt_analysis;"""
    result = pd.read_sql(query, conn)
    st.metric(label="No. of Indicators =",value=result["Total_Indicators"][0])
    
if Ques == "Display the first 10 records of the dataset.":
    st.subheader("First 10 Records of Dataset")
    query = """SELECT TOP 10* FROM debt_analysis;"""
    result = pd.read_sql(query, conn)
    st.dataframe(result)
    
if Ques == "Calculate the total global debt.":
    st.subheader("Total Global Debt")
    query = """SELECT SUM(Debt) AS Total_Global_Debt FROM debt_analysis;"""
    result = pd.read_sql(query, conn)
    st.metric(label="Global Debt =",value=result["Total_Global_Debt"][0])
    
if Ques == "List all unique indicator names.":
    st.subheader("Unique Indicator Names")
    query = """SELECT DISTINCT Indicator_Name FROM debt_analysis;"""
    result = pd.read_sql(query, conn)
    st.dataframe(result)
    
if Ques == "Find the number of records for each country.":
    st.subheader("Number of Records for Each Country")
    query = """SELECT Country_Name,COUNT(*) AS Total_Records FROM debt_analysis GROUP BY Country_Name ORDER BY Total_Records DESC;"""
    result = pd.read_sql(query, conn)
    st.dataframe(result)
    
if Ques == "Display all records where debt is greater than 1 billion USD.":
    st.subheader("Records with Debt Greater Than 1 Billion USD")
    query = """SELECT * FROM debt_analysis WHERE Debt > 1000000000;"""
    result = pd.read_sql(query, conn)
    st.dataframe(result)
    
if Ques == "Find the minimum, maximum, and average debt values.":
    st.subheader("Debt Statistics")
    query = """SELECT MIN(Debt) AS Minimum_Debt,MAX(Debt) AS Maximum_Debt,AVG(Debt) AS Average_Debt
    FROM debt_analysis;"""
    result = pd.read_sql(query, conn)
    col1, col2, col3 = st.columns(3)
    col1.metric(label="Minimum Debt =",value=result["Minimum_Debt"][0])
    col2.metric(label="Maximum Debt =",value=result["Maximum_Debt"][0])
    col3.metric(label="Average Debt =",value=result["Average_Debt"][0])
    
if Ques == "Count total number of records in the dataset.":
    st.subheader("Total Records in Dataset")
    query = """SELECT COUNT(*) AS Total_Records FROM debt_analysis;"""
    result = pd.read_sql(query, conn)
    st.metric(label="Total Records =",value=result["Total_Records"][0])

if Ques == "Find the total debt for each country.":
    st.subheader("Total Debt for Each Country")
    query = """SELECT Country_Name,SUM(Debt) AS Total_Debt FROM debt_analysis GROUP BY Country_Name ORDER BY Total_Debt DESC;"""
    result = pd.read_sql(query, conn)
    st.dataframe(result)
    
if Ques == "Display the top 10 countries with the highest total debt":
    st.subheader("Top 10 Countries with Highest Total Debt")
    query = """SELECT TOP 10 Country_Name, SUM(Debt) AS Total_Debt FROM debt_analysis GROUP BY Country_Name ORDER BY Total_Debt DESC ;"""
    result = pd.read_sql(query, conn)
    st.dataframe(result)
    
if Ques == "Find the average debt per country.":
    st.subheader("Average Debt Per Country")
    query = """SELECT Country_Name,AVG(Debt) AS Average_Debt FROM debt_analysis GROUP BY Country_Name ORDER BY Average_Debt DESC;"""
    result = pd.read_sql(query, conn)
    st.dataframe(result)
    
if Ques == "Calculate total debt for each indicator.":
    st.subheader("Total Debt for Each Indicator")
    query = """SELECT Indicator_Name, SUM(Debt) AS Total_Debt FROM debt_analysis GROUP BY Indicator_Name ORDER BY Total_Debt DESC;"""
    result = pd.read_sql(query, conn)
    st.dataframe(result)
    
if Ques == "Identify the indicator contributing the highest total debt.":
    st.subheader("Indicator with Highest Total Debt")
    query = """SELECT TOP 1 Indicator_Name, SUM(Debt) AS Total_Debt FROM debt_analysis GROUP BY Indicator_Name ORDER BY Total_Debt DESC ;"""
    result = pd.read_sql(query, conn)
    st.metric(label="Highest Debt Indicator =",value=result["Indicator_Name"][0])
    st.metric(label="Total Debt =", value=result["Total_Debt"][0])
    
if Ques == "Find the country with the lowest total debt.":
    st.subheader("Country with Lowest Total Debt")
    query = """SELECT TOP 1 Country_Name, SUM(Debt) AS Total_Debt FROM debt_analysis GROUP BY Country_Name ORDER BY Total_Debt ASC ;"""
    result = pd.read_sql(query, conn)
    st.metric(label="Lowest Debt Country =",value=result["Country_Name"][0])
    st.metric(label="Total Debt =",value=result["Total_Debt"][0])
    
if Ques == "Calculate total debt for each country and indicator combination.":
    st.subheader("Total Debt by Country and Indicator")
    query = """
    SELECT Country_Name, Indicator_Name,SUM(Debt) AS Total_Debt FROM debt_analysis GROUP BY Country_Name, Indicator_Name ORDER BY Total_Debt DESC;"""
    result = pd.read_sql(query, conn)
    st.dataframe(result)
    
if Ques == "Count how many indicators each country has.":
    st.subheader("Number of Indicators per Country")
    query = """SELECT Country_Name,COUNT(DISTINCT Indicator_Name) AS Total_Indicators FROM debt_analysis GROUP BY Country_Name ORDER BY Total_Indicators DESC;"""
    result = pd.read_sql(query, conn)
    st.dataframe(result)
    
if Ques == "Display countries whose total debt is above the global average.":
    st.subheader("Countries Above Global Average Debt")
    query = """SELECT Country_Name,SUM(Debt) AS Total_Debt FROM debt_analysis
    GROUP BY Country_Name HAVING SUM(Debt) > (SELECT AVG(Total_Debt)
    FROM (SELECT SUM(Debt) AS Total_Debt FROM debt_analysis GROUP BY Country_Name) AS Country_Debt)
    ORDER BY Total_Debt DESC;"""
    result = pd.read_sql(query, conn)
    st.dataframe(result)
    
if Ques == "Rank countries based on total debt (highest to lowest).":
    st.subheader("Country Debt Ranking")
    query = """SELECT Country_Name, SUM(Debt) AS Total_Debt,RANK() OVER (ORDER BY SUM(Debt) DESC) AS Debt_Rank
    FROM debt_analysis GROUP BY Country_Name ORDER BY Debt_Rank;"""
    result = pd.read_sql(query, conn)
    st.dataframe(result)
    
if Ques == "Find the top 5 indicators contributing most to global debt.":
    st.subheader("Top 5 Indicators Contributing to Global Debt")
    query = """SELECT TOP 5 Indicator_Name,SUM(Debt) AS Total_Debt FROM debt_analysis
    GROUP BY Indicator_Name ORDER BY Total_Debt DESC ;"""
    result = pd.read_sql(query, conn)
    st.dataframe(result)
if Ques == "Calculate percentage contribution of each country to total global debt.":
    st.subheader("Country Contribution to Global Debt (%)")
    query = """
    SELECT Country_Name,SUM(Debt) AS Total_Debt,ROUND((SUM(Debt) * 100.0) / (SELECT SUM(Debt) FROM debt_analysis),2) AS Debt_Percentage
    FROM debt_analysis GROUP BY Country_Name ORDER BY Debt_Percentage DESC;"""
    result = pd.read_sql(query, conn)
    st.dataframe(result)
    
if Ques == "Identify the top 3 countries for each indicator based on debt.":
    st.subheader("Top 3 Countries for Each Indicator")
    query = """WITH CountryIndicatorDebt AS (SELECT Country_Name, Indicator_Name, SUM(Debt) AS Total_Debt, ROW_NUMBER() OVER (PARTITION BY Indicator_Name ORDER BY SUM(Debt) DESC) AS Rank_No
        FROM debt_analysis GROUP BY Country_Name, Indicator_Name)
    SELECT Country_Name,Indicator_Name,Total_Debt,Rank_No
    FROM CountryIndicatorDebt WHERE Rank_No <= 3 ORDER BY Indicator_Name, Rank_No;"""
    result = pd.read_sql(query, conn)
    st.dataframe(result)
    
if Ques == "Find the difference between maximum and minimum debt for each country.":
    st.subheader("Debt Difference (Maximum - Minimum) for Each Country")
    query = """SELECT Country_Name,MAX(Debt) AS Maximum_Debt,MIN(Debt) AS Minimum_Debt,(MAX(Debt) - MIN(Debt)) AS Debt_Difference
    FROM debt_analysis GROUP BY Country_Name ORDER BY Debt_Difference DESC;"""
    result = pd.read_sql(query, conn)
    st.dataframe(result)
    
if Ques == "Create a view for the top 10 countries with highest debt.":
    st.subheader("Top 10 Countries with Highest Debt")
    query = """SELECT TOP 10 Country_Name,SUM(Debt) AS Total_Debt FROM debt_analysis GROUP BY Country_Name ORDER BY Total_Debt DESC;"""
    result = pd.read_sql(query, conn)
    st.dataframe(result)
    
if Ques == "Categorize countries into:High Debt,Medium Debt,Low Debt":
    st.subheader("Country Debt Categories")
    query = """
    SELECT Country_Name,SUM(Debt) AS Total_Debt,
        CASE
            WHEN SUM(Debt) > 1000000000 THEN 'High Debt'
            WHEN SUM(Debt) BETWEEN 500000000 AND 1000000000 THEN 'Medium Debt'
            ELSE 'Low Debt'
        END AS Debt_Category
    FROM debt_analysis GROUP BY Country_Name ORDER BY Total_Debt DESC;"""
    result = pd.read_sql(query, conn)
    st.dataframe(result)
    
if Ques == "Use window functions to calculate cumulative debt per country.":
    st.subheader("Cumulative Debt Per Country")
    query = """SELECT Country_Name,Year,Debt,SUM(Debt) OVER (PARTITION BY Country_Name ORDER BY Year) AS Cumulative_Debt
    FROM debt_analysis ORDER BY Country_Name, Year;"""
    result = pd.read_sql(query, conn)
    st.dataframe(result)
    
if Ques == "Find indicators where average debt is higher than overall average debt.":
    st.subheader("Indicators Above Overall Average Debt")
    query = """SELECT Indicator_Name,AVG(Debt) AS Average_Debt FROM debt_analysis GROUP BY Indicator_Name
    HAVING AVG(Debt) > (SELECT AVG(Debt)FROM debt_analysis) ORDER BY Average_Debt DESC;"""
    result = pd.read_sql(query, conn)
    st.dataframe(result)
    
if Ques == "Identify countries contributing more than 5% of global debt.":
    st.subheader("Countries Contributing More Than 5% of Global Debt")
    query = """SELECT Country_Name,SUM(Debt) AS Total_Debt,ROUND((SUM(Debt) * 100.0) / (SELECT SUM(Debt) FROM debt_analysis),2) AS Debt_Percentage
    FROM debt_analysis GROUP BY Country_Name
    HAVING(SUM(Debt) * 100.0) / (SELECT SUM(Debt) FROM debt_analysis) > 5 ORDER BY Debt_Percentage DESC;"""
    result = pd.read_sql(query, conn)
    st.dataframe(result)
    
if Ques == "Find the most dominant indicator (highest contribution) for each country.":
    st.subheader("Most Dominant Indicator for Each Country")
    query = """SELECT Country_Name,Indicator_Name,Total_Debt
    FROM(SELECT Country_Name,Indicator_Name,SUM(Debt) AS Total_Debt,RANK() OVER (PARTITION BY Country_Name ORDER BY SUM(Debt) DESC) AS Debt_Rank
    FROM debt_analysis GROUP BY Country_Name, Indicator_Name) AS Ranked_Indicator WHERE Debt_Rank = 1 ORDER BY Total_Debt DESC;"""
    result = pd.read_sql(query, conn)
    st.dataframe(result)    
