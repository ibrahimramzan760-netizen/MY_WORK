#                                          " TASK 1 "
import numpy as np

raw_scores = [35, 42, 28, 50, 19, 45]
data=np.array(raw_scores)
print("\n",data)
data_2=data*2
print("\n100-point scale:",data_2)
data_3=data_2+5
print("\n 5- Bonus Points:",data_3)
print("\nHighest Score:", data_3.max(),"\n")


print("\n ---------NOW GOING FOR TASK 2--------\n")


#                                            " TASK 2 "
import numpy as np

sales = np.array([
    [120, 150, 130, 170, 200],   # Product A
    [80,  90,  85,  95,  100],   # Product B
    [200, 210, 190, 220, 230]    # Product C
])
week_sales=sales.sum(axis=1)
print("\nTotal sales for each product across the week:",week_sales,"\n")
days_sale=sales.sum(axis=0)
print("\nTotal sales for each day across all products:",days_sale,"\n")
print("\nHighest single-day sale in the whole array:",sales.max(),"\n")
print("\nAverage sale across the entire store:",sales.mean(),"\n")




#            " PRACTICE OF MACHINE LEARNING DAY 1 IN WHICH WE PRACTICE ABOUT NUM PY "
# THIS IS CALLED NUMERICAL COMPUTING IN PYTHON A COMPREHENSIVE GUIDE TO ARRAYS , VECTORIZATION 
# AND MATHEMATICAL OPERATIONS 
# "AB JAISAY PYTHON MAY SIMPLE LISTS HOOTI HAIN JIN KI 
# DATA TYPES  DIFF HOTTI HAI , MEMORY KA HEAVY USAGE OR DIFFERENRT POSITION 
# PR DATA KO SAVE KRTA HA OR SLOW B HA 
# BUT NUMPY MAY JO ARRAY HA "NUMPY ARRAY " WOH IS KA BILKUL ULT HA 
# YAH IK HII DATA TYTPE PR HOOTI HA MUSHTAMIL MEMORY PR BURDEN NHI DAALTI OR DAAATA K BLOCKS 
# BNAA KR SAVE KRTI HGA TAAKAY USER KO EASILY PTA LG JYEEE K KYA CHEEZ KAHAN HA OR YAH LIST
# SAY KAHII GUNAAH FAST HA OR NUM PY BUILT IN HOOOTI HA  "
import numpy as np
# ...idher "as np "joo likha howa ha hum is ko idher "abbrevation" they rhay hain ...
# ... WE ARE GOING TO DISCUSS THAT HOW TO CONVERT A PYTHON LIST INTO A NYUMPY ARRAY ...
# ... ONE MORE IMP CONCEPT THAT THE LIST CONTAINS DIFF TYPES OF DATA TYPES AT ONE TIME BUT THE 
# NUM PY CONTAINS ONLY ONE DATA TYPE AT A SINGLE TIME ...
list=[10, 20, 30, 40]
array_1=np.array(list)
# AB LIST KO HUM SEEDHA B np.array (list )may list ki jagah may daal kr bna sktay hain 
# ... ONE MORE CONCEPT THAT THE ARRAY WHICH CONTAINS THE 1 BY 1 ORDER IS CALLED VECTOR(1d)
# ... OR THE ARRAY WHICH IS OF the  order 2 BY 2 OR 3 BY 3 IS CALLED  MATRIX (2d,3d)
print(array_1,"\n")


# ...THE DIRECT METHOD FOR CREATING A  1D ARRAY IS .....


array_1=np.array([10,20,30,40])
print(array_1,"\n")


# ...Creating a 2D array (matrix) from a list of lists...IT CAN ALSO BE CREATED TO 3D BY 
# ADDING A ONE MORE LIST TO list_2

list_2=[[1, 2, 3],[4, 5, 6]]
array_2=np.array(list_2)
print(array_2,"\n")


# ...DIRECT METHOD OF CREATING A 2D OR 3D ARRAY...
array_2=np.array([[1, 2, 3],[4, 5, 6]])
print(array_2,"\n")



# ...NOW WE ARE GOING TO USE THAT FUNCTIONS WHICH ARE BUILT IN NUMPY TO GENENRATE ARRAY...
# ...AB IN MAY YAH B HAAA K K HUM "ONES" (TO CREATE AN ARRAY CONTAINING" 1 " WHICH CAN BE 1D
#  OR 2D OR 3D ),"ZEROS"(TO CREATE AN ARRAY CONTAINING" 0 " WHICH CAN BE 1D OR 2D OR 3D )
# "RANGE"(TO CREATE AN ARRAY CONTAINING" NUM IN ARANGE OF GIVEN DATA  " WHICH CAN ONLY BE  1D  )
# KO USE KRAIN GAY 


#  Create an array of five zeros
zeros_array = np.zeros(5)
print("\nZeros:", zeros_array,"\n")
#  Create a MATRIX of three zeros WHICH CAN BE 2D((2,2)) OR 3D((3,3)) 
zeros_matrix = np.zeros((3,3))                                    
print("\nZeros:", zeros_matrix,"\n")

#  Create an array of three ones 
ones_array=np.ones(3)
print("\nONES:", ones_array,"\n")

#  Create a MATRIX of three ones WHICH CAN BE 2D((2,2)) OR 3D((3,3))
ones_matrix=np.ones((3,3))
print("\nONES:", ones_matrix,"\n")


# Create an array with numbers from 0 up to (but not including) 10 by using "arange"
arange_array=np.arange(10)
print("\nARange Array:", arange_array)

# Create 5 evenly spaced numbers exactly between 1 to 10  by using " linsapce"
# ...AB IS "LINSPACE " MAY IK CHOOTA SA HA CONCEPT K IS MAY PHLAY NUMBER KA MATLAB HA 
# K START YAHAAN SAY HOONA  HA OR 2SRAY KA HA K END YAHAAN HOONA HA OR 3RD WAALAY KA HA 
# K SPACE DONO K DERMIYAAN ITNI HOO LIKE ITNI SPACING K BAAD YAH AAYE (1,10,5)


#                   Spacing formula ="End−Start​/Number of values(for spacing )−1"



linspace_array=np.linspace(1,10,3)
print("\nLinspace Array:", linspace_array,"\n")


 
#                                        """**Array Attributes**"""

# Understanding the structure of your data is crucial in data science
# .shape, .size, aur .dtype arrays par bhi lagti hain.
my_matrix = np.array([[10, 20, 30],
                      [40, 50, 60]])

print("Matrix:\n", my_matrix)

# .shape returns (rows, columns)
print("\nShape (Rows, Columns):", my_matrix.shape)

# .size returns the total number of items inside
print("Total elements (Size):", my_matrix.size)

# .dtype returns the data type (e.g., integers, floats)
print("Data type (Dtype):", my_matrix.dtype)


# """**Vectorization vs. Python Lists**"""

# Vectorization applies operations to the whole array instantly, avoiding slow loops.
# AB IS MAY CONCEPTT AA RHA HA VECTORIZATION KA MATLAB HUM NUMPY MAY APNI ARRAY OR 
# OR APNAY MATRIX PR SEEDHA SEEDHA KOIII B OPPERATION LGTA SKTAY HAIN 

print("Task: Apply a 20% discount to all prices.")

# 1. The Python List Way (Requires a loop)
# AB PYTHON MAY AGR HUMMAY KISSI LIST  KOO KISSI SAY MULTIPLY KRWAANA HOO TU 
# TU HUMMay LOOP LGAANI PRTI HA LIKE THIS 
prices_list = [100, 200, 300]
discounted_list = [price * 0.8 for price in prices_list]
print("Python List Result:", discounted_list)

# 2. The NumPy Vectorization Way (Clean, fast, no loop)
prices_array = np.array([100, 200, 300])
# LAKIN NUMPY MAY HUM YAH KAAM SEEDHA SEEDHA KR SKTRAY HAIN  LIKE THIS 
discounted_array = prices_array * 0.8
print("NumPy Array Result:", discounted_array)

#                                      """**Basic Element-wise Math**"""

# Math operations happen element-by-element when arrays are" The Same Size"
# JUB NAY MATHEMATICAL OPERATIONS KO LGAANA HA TU ORDER AK HYAAL RKHNA HA ZARROR K SAME HOOO

array_a = np.array([10, 20, 30])
array_b = np.array([2, 5, 10])

print("Array A:", array_a)
print("Array B:", array_b)

print("\nAddition (+):", array_a + array_b)
print("Subtraction (-):", array_a - array_b)
print("Multiplication (*):", array_a * array_b)
print("Division (/):", array_a / array_b)

# Universal Functions (ufuncs)

print("Add:", np.add(array_a, array_b))
print("Subtract:", np.subtract(array_a, array_b))
print("Multiply:", np.multiply(array_a, array_b))
print("Divide:", np.divide(array_a, array_b))
print("Power:", np.power(array_a, array_b))
print("Absolute:", np.abs(array_a))
print("Square:", np.square(array_a))
print("Sqrt:", np.sqrt(array_a))
print("Greater:", np.greater(array_a, array_b))
print("Less:", np.less(array_a, array_b))
print("Equal:", np.equal(array_a, array_b))
print("Not Equal:", np.not_equal(array_a, array_b))
print("Greater Equal:", np.greater_equal(array_a, array_b))
print("Less Equal:", np.less_equal(array_a, array_b))


#                                                 "OUPUT"




# Add:          [12 25 40]
# Subtract:     [ 8 15 20]
# Multiply:     [ 20 100 300]
# Divide:       [5. 4. 3.]
# Power:        [        100  3200000 590490000000]
# Absolute:     [10 20 30] CHNAGES -VE TO +VE 
# Square:       [100 400 900]
# Sqrt:         [3.16227766 4.47213595 5.47722558]

# Greater:      [ True  True  True]
# Less:         [False False False]
# Equal:        [False False False]
# Not Equal:    [ True  True  True]
# Greater Equal: [ True  True  True]
# np.greater_equal() ka matlab hota hai:

# "Kya pehla number doosre number se bara YA barabar hai?"

# Tumhare arrays:

# array_a = np.array([10, 20, 30])
# array_b = np.array([2, 5, 10])

# np.greater_equal(array_a, array_b)

# Element by element check hoga:

# 10 >= 2   → True
# 20 >= 5   → True
# 30 >= 10  → True

#         "SIMMILARLY FOR LESS"


# Less Equal:    [False False False]







# """**Aggregations and Axes**"""

data = np.array([[1, 2, 3],
                 [4, 5, 6]])

print("Matrix:\n", data)

# Summarize the entire matrix
print("\nTotal Sum:", data.sum())
print("Highest Value:", data.max())
print("Average (Mean):", data.mean())

# The concept of Axes in 2D arrays:
# Axis 0: Travels DOWN the rows (gives you the sum of each column) FOR 2D OR 3D 
print("\nSum of Columns (Axis 0):", data.sum(axis=0))

# Axis 1: Travels ACROSS the columns (gives you the sum of each row)
print("Sum of Rows (Axis 1):", data.sum(axis=1))










