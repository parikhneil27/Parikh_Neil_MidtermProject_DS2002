Attestation: The work attached was created per the terms of the syllabus and the honor code. Generative AI was used responsibly.

Author: Neil Parikh (fya2rc)
DS2002 F25
Professor Jon Tupitza

## Overview

In this project, I used the chinook-database, which is a sample database that models a digital media store. This dataset allows for easy demonstration of data pipelines and ETL workflows, which is why I chose it for my project.

This database includes 11 main tables, including Artist, Album, Track, Genre, MediaType, Customer, Invoice, InvoiceLine, Employee, Playlist, PlaylistTrack

Below is a data map created by sqllitetutorial.net (https://www.sqlitetutorial.net/sqlite-sample-database/)

![Chinook Database Organization](image-1.png)

## My Process:
### 1. Data Extraction

I pulled data from Chinook SQLite database (forked from github). 

In addition, I pulled data from: 
customers_extra.csv - included a loyalty status column for customers

discounts.json - provided discount information for some purchases

Note - Loyalty status and discounts (from the .csv and .json files) were arbitrarily generated. It is just meant to demonstrate the process of merging the data.

### 2. Transformation

I cleaned and standardzed columns by renaming and dropping duplicates. After which, I used Pandas (in etl_load.py) to combine data sources. 

### 3. Loading

I logged the cleaned and joined data into a new SQLite database midterm_dw.db. This contains the dimension tables (3):
1- dim_customer (Containing customer id, first and last name, country, and loyalty status)
2- dim_date 
3- dim_product (Containing track id, name, album id, title, artistid, artist name)

as well as the fact table (1):
1- fact_sales (invoice ID, customer ID, Invoice Date, and total $) - this is where the JSON discount data is integrated.


## Results

All queries in `queries.sql` executed successfully to create the following tables:
1. Revenue by year (used fact_sales and dim_date, summed sales totals ($) for each year and grouped rows by year)

Year  total_sales
----  -----------
2021  449.31     
2022  481.35     
2023  469.43     
2024  477.48     
2025  450.58     

2. Top 5 customers by total spend (used fact_sales and dim_customer, found the top 5 customers based on how much they had spent total.)

FirstName  LastName    loyalty  total_spent
---------  ----------  -------  -----------
Helena     Holý        Gold     49.62      
Richard    Cunningham  Gold     47.62      
Luis       Rojas       Silver   46.62      
Hugh       O'Reilly    Gold     45.62      
Ladislav   Kovács      Bronze   45.62   

3. Sales by country  (used fact_sales and dim_customer, aggregated customer sales by country and showed which countries generate the most revenue)

Country         total_sales
--------------  -----------
USA             523.06     
Canada          303.81     
France          195.1      
Brazil          190.05     
Germany         156.33     
United Kingdom  112.86     
Czech Republic  90.24      
Portugal        77.24      
India           75.26      
Chile           46.62      
Ireland         45.62      
Hungary         45.62      
Austria         42.62      
Finland         41.62      
Netherlands     40.62      
Norway          39.62      
Sweden          38.62      
Spain           37.62      
Poland          37.62      
Denmark         37.62      
Belgium         37.62      
Australia       37.62      
Argentina       37.62      
Italy           37.52      

4. Sales by year and country (3-table join, joined fact_sales, dim_date, and dim_customer. This allowed for calculation of sale by year and country.)
Year  Country         total_sales
----  --------------  -----------
2021  USA             103.95     
2021  Canada          57.42      
2021  Germany         53.31      
2021  Brazil          37.62      
2021  France          35.64      
2021  United Kingdom  25.74      
2021  Poland          15.84      
2021  Chile           15.84      
2021  Portugal        11.88      
2021  Australia       11.88      
2021  Norway          10.89      
2021  Czech Republic  10.89      
2021  India           9.9        
2021  Netherlands     8.91       
2021  Finland         8.91       
2021  Ireland         6.93       
2021  Belgium         6.93       
2021  Sweden          5.94       
2021  Denmark         5.94       
2021  Italy           1.98       
2021  Austria         1.98       
2021  Spain           0.99       
2022  USA             102.98     
2022  Canada          76.26      
2022  Brazil          41.6       
2022  France          39.6       
2022  Hungary         32.75      
2022  United Kingdom  30.69      
2022  Austria         27.77      
2022  Germany         25.74      
2022  Chile           17.91      
2022  India           17.83      
2022  Argentina       11.88      
2022  Italy           10.79      
2022  Czech Republic  9.9        
2022  Poland          8.91       
2022  Sweden          7.93       
2022  Portugal        6.93       
2022  Denmark         6.93       
2022  Spain           1.98       
2022  Netherlands     1.98       
2022  Australia       0.99       
2023  USA             103.01     
2023  Canada          55.29      
2023  Germany         48.57      
2023  France          42.61      
2023  Ireland         32.75      
2023  India           24.75      
2023  Belgium         24.75      
2023  Spain           22.77      
2023  Brazil          19.8       
2023  Norway          17.84      
2023  United Kingdom  17.82      
2023  Finland         15.88      
2023  Netherlands     12.9       
2023  Czech Republic  12.87      
2023  Portugal        8.91       
2023  Chile           5.94       
2023  Australia       1.98       
2023  Argentina       0.99       
2024  USA             127.98     
2024  Brazil          53.41      
2024  Canada          42.57      
2024  France          36.66      
2024  Portugal        24.77      
2024  Sweden          24.75      
2024  Australia       22.77      
2024  Czech Republic  19.83      
2024  Germany         18.81      
2024  Italy           15.84      
2024  Denmark         15.84      
2024  Poland          11.88      
2024  Hungary         11.88      
2024  Austria         11.88      
2024  India           10.89      
2024  United Kingdom  9.9        
2024  Norway          8.91       
2024  Chile           6.93       
2024  Netherlands     0.99       
2024  Finland         0.99       
2025  USA             85.14      
2025  Canada          72.27      
2025  France          40.59      
2025  Brazil          37.62      
2025  Czech Republic  36.75      
2025  United Kingdom  28.71      
2025  Portugal        24.75      
2025  Argentina       24.75      
2025  Netherlands     15.84      
2025  Finland         15.84      
2025  India           11.89      
2025  Spain           11.88      
2025  Germany         9.9        
2025  Italy           8.91       
2025  Denmark         8.91       
2025  Ireland         5.94       
2025  Belgium         5.94       
2025  Norway          1.98       
2025  Poland          0.99       
2025  Hungary         0.99       
2025  Austria         0.99       


Note:
I had to restart this project somewhat last minute after realizing that I had chosen a different dataset that was not suitable for this project. Also, I had a lot of difficulty adapting the code from previous labs for this project. For these reasons, my apologies if my submission seems messy. I figured demonstrating I knew how to integrate the .csv and .json data was more important than finding real world data.

Additionally, although I did integrate the JSON discount data, I believe that it was integrated incorrectly somehow. I believe this to be an arithmetic issue, though I can't pin down exactly how. Many of the dollar total amounts generated by the queries.sql file seem to be about 90% lower than expected. I hope that this will still satisfy the integration of data from at least 3 sources requirement.

Neil parikh