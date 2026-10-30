#                                          PANADS (DATA FRAMES AND OTHER) 
import pandas as pd 
# pandas may joo data hummay milla kray ag naa yah PYTHON KI DICTIONARYKI FORNMAT MAY HOO GA 
# Haan yr 😄 DataFrame ko data ka structured set keh sakte ho, lekin thora clearly samjho.

# 🔹 DataFrame kya hota hai?

# DataFrame ek 2-dimensional data structure hai, jo data ko rows aur
#  columns ki form mein store karta hai.

# Example:

# Name	Age	Salary
# Ali	20	30000
# Ahmed	25	40000
# Sara	22	35000




data=  {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva'],
    'Age': [25, 32, 22, 45, 29],
    'Department': ['HR', 'Engineering', 'Marketing', 'Engineering', 'Sales'],
    'Salary': [60000, 110000, 55000, 130000, 75000]
}
#    AB SUB SAY PHLAY HUM NAY IS KO DATA FRAME MAY CONVERT KRNA HA PANADS K DATA FRAME MAY 
# JIS KI KUCH NISHAANIYAAN YAH HAIN 
# 1) INDEX HOOO GA MOSTLY SIDE PR 
# 🔹 DataFrame ki 3 pehchaan
# Pehchaan	Matlab
# pd.DataFrame()	DataFrame banane ka function
# Rows aur Columns	Table jaisa structure
# type(df)	DataFrame ka type check karna
# 🔹 Type check karna
# print(type(df))

# Output:

# <class 'pandas.core.frame.DataFrame'>
# 2. Convert the dictionary into a Pandas DataFrame
# pd.DataFrame() specifically Pandas ka function hai.yaani NORMALY YAH PANDAS MAY HII USE HOOGA 
df=pd.DataFrame(data)
print(df)
print(type (df))

# NOW WE ARE GOING TO CREATE A MOCK CSV FILE OK NAMED AS employee.csv 
# df → Tumhara DataFrame (table)
# .to_csv() → DataFrame ko CSV format mein convert karke save karta hai.
# "employee.csv" → File ka naam
# index=False → DataFrame ka index (0, 1, 2...) file mein save nahi karega.INDEX MEANS 
# YAANI SIDE PR JO COUNTING AATI HA  HUM IS LINE KO "df.to_csv("employee.csv" , index=False )"
# IS TARAH B LIKH  SKTAY HAIN LIKE THIS :

df.to_csv("employee.csv" , index=False )
print("SUCCESSFULLY OUR CSV HAS BEEN CREATED ")

# simple alfazz may hum read lkrtay waqt IS LIYAY VARIABLE K EQUAL RKHA HA KYOON K 
# HUM PHIR US KO PRINT MAY LIKH DATA FRAME HAAASIL KR SKTAY HAIN WARAN PHIR VARIABLE K BAGAIR 
# YAH HA 
# pd.read_csv("employee.csv")

# Ye CSV ko read karke DataFrame return karta hai.

# Agar tum usko print() ke andar daal do:

# print(pd.read_csv("employee.csv"))

# Toh DataFrame direct print ho jayega.
loaded_df=pd.read_csv("employee.csv")

print("\n",loaded_df,"\n")
# kya 

# Haan yr 😄 Bilkul, read_csv() mein bhi index=False likh sakte ho?

# Nahi, read_csv() mein index=False kaam nahi karta, kyunki index parameter reading ke liye nahi hota.

# 2. Inspect the first 3 rows (Great for large datasets)  yah jub humaara dat aset kaafi bra hoo 
# tub yah use hoo ga yaani jub hummay us may say specific num ka data chahiyay hoo matlab
#  first 3 rows ka ok or is k liyay use hooga      "  head()"   ka func 
print("\--- First 3 Rows ---")
print(loaded_df.head(3))




# 3. Get technical information about the columns and data types YAH SIMPLY AGER HUM
#  KAHAIN TU YAH DATA TYPE KO BTAYEE GA OR YAH OR U SNAY KITNI SPACE KO USE KIYA HA YAH BTAYEE GA 
print("Technical info")
loaded_df.info()
# info jub lgay ga tru us waqt hum is ko kissi b variable k equal nhi lay sktay hain lakin 
# jub WHIII DESCRIBE LG RHA HOOGA TU US WAQT HUMM VARIBLE K EQUAL LAYNA ZARRORI HOO 
# GA  HUMMARAY LIYAYY 
# info may object aa rha ha is may us ka matlab ha 
# "object = Text/String data (aksar)"




# 4. Get quick statistical summaries for numerical columns (Age, Salary)
print("\n--- Data Summary ---")
print(loaded_df.describe())

# |describe ka  Function  ka | Matlab    ha :            |
# | -------- | --------------------- |
# | `count`  | Kitna data hai        |
# | `mean`   | Average               |
# | `std (standard Deviation)   | Data kitna spread hai |
# | `min`    | Sabse choti value     |
# | `max`    | Sabse bari value      |
# standard deviation ka matlab ha k hummaara data Yr 😄 STD (Standard Deviation) ka kaam ye pata lagana 
# hai ke tumhare data mein kitna variation hai.
# Variation ka matlab hai data ki values mein difference ya farq hona. simply agr hum khay
# tu is ka matlab ha k hummaray data ka apis may kitna ha faraq .



#                                                   " Filtering Data "
# AB IS KA KYA KAAM HA YAH AGR HUMMAY HUMMARAY DAT SET MAY SAY KOIM SPECIFIC CHEEZ KA DATA 
# CHAAHIYAY TUB YAH USE HOOTA HA FILTERING OF DATA JUB K" HEAD "KA KAAM HA K 
# SHORO SAY YAANI 1ST ROW KA DATA 
# SAY LAY KR JAHAN TK HUMMAY CHAAAHIAY WAHAAN TK DAT ATHEY GA HUMMAY 
# LAKIN FILTERING OF DATA MAY HUM SPECIFIC DEMAND K MUTAABIK HUM APNA DATA LAY SKTAY HAIN 
# LIKE :


# CONDITION: FIND EMPLOYES LESS THAN 30 (FOR SINGLE CONDITON )
older_staff=loaded_df[loaded_df["Age"]>30]
print("--- Employees Older Than 30 ---")
print(older_staff)
# THIS IS FOR MULTIPLE COND :
# Multiple Conditions (AND): Engineering department AND salary > 120,000
# Remember to wrap each condition in parentheses ()
high_paid_engineers = loaded_df[(loaded_df["Department"] == "Engineering") & (loaded_df["Salary"] > 120000)]
print("\n--- High Paid Engineers ---")
print(high_paid_engineers)

# Multiple Conditions (OR): HR department OR Sales department
multi_departments=loaded_df[(loaded_df["Department"]=="HR")| (loaded_df["Department"]=="Sales")]
print("\n--- HR or Sales Team ---")
print(multi_departments)
# JUB IS MAY MULTICONDITIONS KI BAAT AA JYEE TU "AND | OR " CHLAY GA OK JUBB DO NEED K MUTAABIQ
# 🔹 AND (&) kab lagayenge?

# Jab tum chahte ho ke dono conditions lazmi puri hon. 
# 🔹 OR (|) kab lagayenge?

# Jab tum chahte ho ke koi ek condition puri ho jaye.


#                                                   "SORITNG DATA"
sorted_by_salary=loaded_df.sort_values(by="Salary")
print("IN SORTED FORM ")
print(sorted_by_salary)
# AB YAHAN CONCEPTAA RHA HA SORTING KA YAANI JUB B HUM "sort_values" ka funs lgye gay 
# tu us waqt humaara by k aagay jo b likha hoo ga woh ascending format may aaye ga lakin jub hum 
# by k saath "ascending=False " KRAIN GAY TU IS SAY YAH HOOGA K HUMAAAR AOUTPUT JIS NAY PHLAY 
# ASCENDING MAY AANA THA AB WOH DESCENDING MAY AAYE GA LAKIN AGR HUM 
# ASCENDING EQUALS TO TRUE LIKHAAY GAY TU OUTPUT PR KOI FARQ NHI PRAY GA OR WOH ASCENDING 
# FORMAT MAY AAYE GA 
sorted_by_age=loaded_df.sort_values(by="Age", ascending=False )
# ab is ka ans JO PHLAY ASCENDING FORMAT MAY AAN ATAH AB YAH DESCENDING MAY AAYE GA
print("SORTED_BY-AGE")
print(sorted_by_age)
# LAKIN AB JUB HUMMAY MYULTIPLE CHAAHIYAY COND KO LGA KR KRNA HA KAAM TUB IS TARAH HOO GA 
# kaam kuch 
complex_sort=loaded_df.sort_values(by=["Department","Salary"] , ascending=[False,True])
# AB IS MAY PHLAY WAALAY KA JO AN SHA WOH AYEE GA DESCENDING MAY OR 2SRAY WAALAY KA JO AN SHA 
# WOH AAY EGA ASCENDING 
print("COMPLEX_SORT")
print(complex_sort)


















