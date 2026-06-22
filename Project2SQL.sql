CREATE DATABASE International_debt;
USE International_debt;
CREATE TABLE Country_metadata (
    Country_code VARCHAR(25) PRIMARY KEY,
    Short_Name VARCHAR(100),
    Income_Group VARCHAR(255),
    Region VARCHAR(100),
    Currency_Unit VARCHAR(255));
CREATE TABLE Series_metadata (
    Series_code VARCHAR(50) PRIMARY KEY,
    Indicator_Name VARCHAR(255),
    Aggregation_method VARCHAR(255));
CREATE TABLE Debt_data (
    Country_Name VARCHAR(100),
    Country_Code VARCHAR(25),
    Series_Code VARCHAR(50),
    Year INT,
    Debt FLOAT,
    FOREIGN KEY (Country_Code)
    REFERENCES country_metadata(Country_code),
    FOREIGN KEY (Series_Code)
    REFERENCES series_metadata(Series_code));
CREATE TABLE Country_series (
    Country_Code VARCHAR(25),
    Series_Code VARCHAR(50),
    FOREIGN KEY (Country_Code)
    REFERENCES country_metadata(Country_code),
    FOREIGN KEY (Series_Code)
    REFERENCES series_metadata(Series_code));
CREATE TABLE Footnote (
    Country_Code VARCHAR(25),
    Series_Code VARCHAR(50),
    Year VARCHAR(20),
    FOREIGN KEY (Country_Code)
    REFERENCES country_metadata(Country_code));

BULK INSERT country_metadata
FROM "C:\Users\priyu\Downloads\INTERNATIONAL DEBT ANALYSIS\cleaned_country_metadata.csv"
WITH
(
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '0x0a',
    TABLOCK
);
BULK INSERT series_metadata
FROM 'C:\Users\priyu\Downloads\INTERNATIONAL DEBT ANALYSIS\cleaned_series_metadata.csv'
WITH
(   FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '0x0a',
    TABLOCK);

BULK INSERT Debt_data
FROM "C:\Users\priyu\Downloads\INTERNATIONAL DEBT ANALYSIS\cleaned_debt_data.csv"
WITH
(   FORMAT='CSV',  
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '0x0a',
    TABLOCK
);

BULK INSERT country_series
FROM "C:\Users\priyu\Downloads\INTERNATIONAL DEBT ANALYSIS\cleaned_country_series.csv"
WITH
(   FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '0x0a',
    TABLOCK);

BULK INSERT footnote
FROM "C:\Users\priyu\Downloads\INTERNATIONAL DEBT ANALYSIS\cleaned_footnote.csv"
WITH
(   FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '0x0a',
    TABLOCK
);

Select * From country_metadata
Select * From country_series
Select * From debt_data
Select * From footnote
Select * From series_metadata
SELECT d.Country_Name,d.Year,d.Debt,c.Region,c.Income_Group,c.Currency_Unit,s.Indicator_Name
INTO debt_analysis
FROM debt_data d 
JOIN country_metadata c ON d.Country_Code = c.Country_code 
JOIN series_metadata s ON d.Series_Code = s.Series_code;
ALTER TABLE debt_analysis
ADD Total_Debt FLOAT,Average_Debt FLOAT;
UPDATE debt_analysis
SET 
    Total_Debt = t.Total_Debt,
    Average_Debt = t.Average_Debt
FROM debt_analysis d
JOIN
(   SELECT Country_Name,SUM(Debt) AS Total_Debt,AVG(Debt) AS Average_Debt FROM debt_analysis
    GROUP BY Country_Name) t
ON d.Country_Name = t.Country_Name;

Select * From debt_analysis

