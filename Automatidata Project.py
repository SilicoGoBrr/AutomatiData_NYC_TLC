#!/usr/bin/env python
# coding: utf-8

# # **Course 2 Automatidata project**
# **Course 2 - Go Beyond the Numbers: Translate Data into Insights**

# You are the newest data professional in a fictional data consulting firm: Automatidata. The team is in an early stage of the project, having only just completed an initial plan of action and some early Python coding work. 
# 
# Luana Rodriquez, the senior data analyst at Automatidata, is pleased with the work you have already completed and requests your assistance with some EDA and data visualization work for the New York City Taxi and Limousine Commission project (New York City TLC) to get a general understanding of what taxi ridership looks like. The management team is asking for a Python notebook showing data structuring and cleaning, as well as any matplotlib/seaborn visualizations plotted to help understand the data. At the very least, include a box plot of the ride durations and some time series plots, like a breakdown by quarter or month. 
# 
# Additionally, the management team has recently asked all EDA to include Tableau visualizations. For this taxi data, create a Tableau dashboard showing a New York City map of taxi/limo trips by month. Make sure it is easy to understand to someone who isn’t data savvy, and remember that the assistant director at the New York City TLC is a person with visual impairments.
# 
# A notebook was structured and prepared to help you in this project. Please complete the following questions.

# ### Course 2 End-of-course project: Exploratory data analysis
# 
# In this activity, you will examine data provided and prepare it for analysis. You will also design a professional data visualization that tells a story, and will help data-driven decisions for business needs. 
# 
# Please note that the Tableau visualization activity is optional, and will not affect your completion of the course. Completing the Tableau activity will help you practice planning out and plotting a data visualization based on a specific business need. The structure of this activity is designed to emulate the proposals you will likely be assigned in your career as a data professional. Completing this activity will help prepare you for those career moments.
# 
# **The purpose** of this project is to conduct exploratory data analysis on a provided data set. Your mission is to continue the investigation you began in C1 and perform further EDA on this data with the aim of learning more about the variables. 
#   
# **The goal** is to clean data set and create a visualization.
# <br/>  
# *This activity has 4 parts:*
# 
# **Part 1:** Imports, links, and loading
# 
# **Part 2:** Data Exploration
# *   Data cleaning
# 
# 
# **Part 3:** Building visualizations
# 
# **Part 4:** Evaluate and share results
# 
# <br/> 
# Follow the instructions and answer the questions below to complete the activity. Then, you will complete an Executive Summary using the questions listed on the PACE Strategy Document.
# 
# Be sure to complete this activity before moving on. The next course item will provide you with a completed exemplar to compare to your own work. 
# 
# 

# # **Visualize a story in Tableau and Python**

# # **PACE stages** 
# 
# 
# <img src="images/Pace.png" width="100" height="100" align=left>
# 
#    *        [Plan](#scrollTo=psz51YkZVwtN&line=3&uniqifier=1)
#    *        [Analyze](#scrollTo=mA7Mz_SnI8km&line=4&uniqifier=1)
#    *        [Construct](#scrollTo=Lca9c8XON8lc&line=2&uniqifier=1)
#    *        [Execute](#scrollTo=401PgchTPr4E&line=2&uniqifier=1)

# Throughout these project notebooks, you'll see references to the problem-solving framework PACE. The following notebook components are labeled with the respective PACE stage: Plan, Analyze, Construct, and Execute.

# <img src="images/Plan.png" width="100" height="100" align=left>
# 
# 
# ## PACE: Plan 
# 
# In this stage, consider the following questions where applicable to complete your code response:
# 1. Identify any outliers: 
# 
# 
# *   What methods are best for identifying outliers?
# *   How do you make the decision to keep or exclude outliers from any future models?
# 
# 

# I will first visualize the data in various forms. The data will be visualized mainly in scatter plots and box plots. Scatter plots will show individual points in a two -axis graph, that way I can see where most of the data lies and look for abnormal distributions for those datapoints.
# For example, it would be weird to see a Total fare for $0 in any kind of normal trip. The same way that it would be abnormal to see very short trips with very high values.
# 
# I would decide to keep or exclude an entry by using those criteria to filter incoming trip data in order to keep the dataset clean and cohesive.

# ### Task 1. Imports, links, and loading
# Go to Tableau Public
# The following link will help you complete this activity. Keep Tableau Public open as you proceed to the next steps. 
# 
# Link to supporting materials: 
# Tableau Public: https://public.tableau.com/s/ 
# 
# For EDA of the data, import the data and packages that would be most helpful, such as pandas, numpy and matplotlib. 
# 

# In[10]:


# Import packages and libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


# **Note:** As shown in this cell, the dataset has been automatically loaded in for you. You do not need to download the .csv file, or provide more code, in order to access the dataset and proceed with this lab. Please continue with this activity by completing the following instructions.

# In[11]:


# Load dataset into dataframe
df = pd.read_csv('2017_Yellow_Taxi_Trip_Data.csv')


# <img src="images/Analyze.png" width="100" height="100" align=left>
# 
# ## PACE: Analyze 
# 
# Consider the questions in your PACE Strategy Document to reflect on the Analyze stage.

# ### Task 2a. Data exploration and cleaning
# 
# Decide which columns are applicable
# 
# The first step is to assess your data. Check the Data Source page on Tableau Public to get a sense of the size, shape and makeup of the data set. Then answer these questions to yourself: 
# 
# Given our scenario, which data columns are most applicable? 
# Which data columns can I eliminate, knowing they won’t solve our problem scenario? 
# 
# Consider functions that help you understand and structure the data. 
# 
# *    head()
# *    describe()
# *    info()
# *    groupby()
# *    sortby()
# 
# What do you do about missing data (if any)? 
# 
# Are there data outliers? What are they and how might you handle them? 
# 
# What do the distributions of your variables tell you about the question you're asking or the problem you're trying to solve?
# 
# 
# 

# The main question is 'What does taxi ridership look like?' So we will mainly explore how long trips are, and perhaps how much they cost in general, not taking tips into account. So:
# 
# -trip_distance
# -pick-up time
# -drop-off time
# -total_ammount
# -tolls_ammount
# 
# That way we can know:
# How long the customers are in the vehicles
# What distance they are travelling
# How much they spend on those trips
# What time of the day they take it
# What days of the week they take them
# What weeks, months and quarters they take rides
# 
# If there is missing data I will contact the data providers in order to verify the information, or, if possible, to complete the missing data. If data is not available I will evaluate if removing the row is adequate, or replacing the corresponding value is possible without compromising the integrity of the data.
# 
# I've already seen some data points that are quite clearly outliers in my Tableu (e.g. a negative fare and other high fares for 0 mile trips). The information should be verified with the provider, and if there is no way to correct it, will be removed from the dataset.

# Start by discovering, using head and size. 

# In[12]:


df.head()


# In[13]:


print('Size is: ',df.size, '   With dimensions: ', df.shape, '\n')


# Use describe... 

# In[14]:


df.describe()


# And info. 

# In[15]:


df.info()


# ### Task 2b. Assess whether dimensions and measures are correct

# On the data source page in Tableau, double check the data types for the applicable columns you selected on the previous step. Pay close attention to the dimensions and measures to assure they are correct. 
# 
# In Python, consider the data types of the columns. *Consider:* Do they make sense? 

# Review the link provided in the previous activity instructions to create the required Tableau visualization. 

# ### Task 2c. Select visualization type(s)

# Select data visualization types that will help you understand and explain the data.
# 
# Now that you know which data columns you’ll use, it is time to decide which data visualization makes the most sense for EDA of the TLC dataset. What type of data visualization(s) would be most helpful? 
# 
# * Line graph
# * Bar chart
# * Box plot
# * Histogram
# * Heat map
# * Scatter plot
# * A geographic map
# 

# Rodriguez specifically asked to provide a box-plot over a time series to see how users make use of the services. On top of it I would make histograms to verify data ranges and spot possible outliers. Line graphs over time series could help visualize the changes in customers use of the service. I also notice that there are location IDs. While I do not have geographical data, taht could prove useful to explore where users tend to use the service more and how that changes through the year. If ther is a way to assign geographical coordinates to those IDs I could make a visualization of a gepgraphic map showing service use with circles of different color and/or size.

# <img src="images/Construct.png" width="100" height="100" align=left>
# 
# ## PACE: Construct 
# 
# Consider the questions in your PACE Strategy Document to reflect on the Construct stage.

# ### Task 3. Data visualization
# 
# You’ve assessed your data, and decided on which data variables are most applicable. It’s time to plot your visualization(s)!
# 

# ### Boxplots

# Perform a check for outliers on relevant columns such as trip distance and trip duration. Remember, some of the best ways to identify the presence of outliers in data are box plots and histograms. 
# 
# **Note:** Remember to convert your date columns to datetime in order to derive total trip duration.  

# In[16]:


# Convert data columns to datetime
df['tpep_pickup_datetime'] = pd.to_datetime(df['tpep_pickup_datetime'])
df['tpep_dropoff_datetime'] = pd.to_datetime(df['tpep_dropoff_datetime'])
df['month'] = df['tpep_pickup_datetime'].dt.month
df['quarter'] = df['tpep_pickup_datetime'].dt.quarter
df.info()


# Running this code shows that there are no NULL values that need assessment in this dataset. It also shows that datetime type transformation and the extraction of information for further use were successful.

# **trip distance**

# In[23]:


# Create box plot of trip_distance
plt.figure(figsize=(12,6))
sns.boxplot(
    data=df,
    x="trip_distance",
    color="#4C72B0"
)

plt.title("NYC Taxi Trip Distance", fontsize=14, pad=12)
plt.ylabel("Trip Duration (Minutes)", fontsize=12)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()


# In[20]:


# Create histogram of trip_distance
plt.figure(figsize=(12,6))
plt.hist(df['trip_distance'], bins = 30, edgecolor='black')
plt.title("Frequency of trip distances")
plt.xlabel("Distance (miles)", fontsize=12)
plt.ylabel("N of trips")


# **Description**
# This plot shows that over 75% of all trips are below 5 miles of distance, and very few are over 30 miles.

# **total amount**

# In[24]:


# Create box plot of total_amount
plt.figure(figsize=(12,6))
sns.boxplot(data=df,x="total_amount", color="#4C72B0")
plt.title('Trip revenue', fontsize=14, pad=12)
plt.ylabel("Total cost (U$D)", fontsize=12)
plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.tight_layout()
plt.show()


# In[14]:


# Create histogram of total_amount
# plt.figure(figsize=(16,6))
# plt.hist(df['total_amount'], bins=50, binrange=(-10,101,5), edgecolor='black')
# plt.title("Frequency of Trip Cost")
# plt.ylabel("N of trips")
# max_val = df['total_amount'].max()
# plt.xticks(np.arange(0, max_val + 5, 10), rotation=45)
# plt.show()

# After creating the first histogram (now commented out) it is clear that there are some values that make it difficult 
# to understand the true distribution of the data.
# To clear this graph we will filter the data to focus on more realistic and frequent values

df_clean = df[df['total_amount']<200]
df_clean.sort_values(by='total_amount', ascending=False).head()
#Remake the graph with the shorter df
plt.figure(figsize=(10,6))
plt.hist(df_clean['total_amount'], bins=range(-0,101,5), edgecolor='black', range=(0,100))
plt.title("Frequency of Trip Cost")
plt.ylabel("N of trips")
plt.xlabel("Trip cost")
plt.xticks(rotation=45)
plt.show()


# These graphs showed that there were some cost values that were likely outliers, as they appear very isolated from other values and represent very high costs even for long trips. It is recommended to remove such values.

# **tip amount**

# In[25]:


# Create box plot of tip_amount
plt.figure(figsize=(16,6))
sns.boxplot(data=df, x='tip_amount', color='#4C72B0')
plt.title('Tip Amount', fontsize=14, pad=10)
plt.ylabel('Tip Amount (U$D)')
plt.show()


# In[17]:


# Create histogram of tip_amount
plt.figure(figsize=(16,6))
plt.hist(df['tip_amount'], bins=range(0,21,1), edgecolor='black')
plt.title('Tip Amount frequency')
plt.xlabel('Tip Amount')
plt.ylabel('N of trips with tip amount')


# **tip_amount by vendor**

# In[11]:


# Create histogram of tip_amount by vendor
#Lets see what the vendors are
df.groupby(df['VendorID']).count()
#Verified there are two vendors, we will use HUE to separate them in the histogram
sns.histplot(
    data=df,
    x='tip_amount',
    bins=20, 
    binrange=(0,25),
    hue='VendorID',
    multiple="dodge",      # Places bars side-by-side
    label=["Vendor 1 (CMT)", "Vendor 2 (VeriFone)"],
    edgecolor="black")


# Next, zoom in on the upper end of the range of tips to check whether vendor one gets noticeably more of the most generous tips.

# In[12]:


# Create histogram of tip_amount by vendor for tips > $10 
df_tips = df[(df["tip_amount"] >= 10) & (df["tip_amount"] <= 25)].copy()

sns.histplot(data=df_tips,
            x='tip_amount',
            hue='VendorID',
            bins=10,
            binrange=(10,25),
            multiple='dodge')


# **Mean tips by passenger count**
# 
# Examine the unique values in the `passenger_count` column.

# In[4]:


df.groupby('passenger_count').size()
#or
df['passenger_count'].value_counts()


# In[14]:


# Calculate mean tips by passenger_count
df_pas_tip = df[['tip_amount', 'passenger_count']].groupby('passenger_count', as_index=False).mean().copy()
df_pas_tip.head()


# In[26]:


# Create bar plot for mean tips by passenger count
# plt.bar(x=df_pas_tip['passenger_count'],
#         height=df_pas_tip['tip_amount'])
# plt.show()
#Commented out for cleanliness

'''While it is evident that 0 is an input mistake, 6 passengers is harder to define. We should consider the possibilty that 
some vehicles can load more passengers, and we should include the possibility in our analysis.'''

df_pas_tip = df_pas_tip[df_pas_tip['passenger_count']>0].copy()
df_pas_tip  #Created a df where min passengers is 1 and max is 6

plt.bar(x=df_pas_tip['passenger_count'],
        height=df_pas_tip['tip_amount'])
plt.show()


# It is apparent that more passengers do not equate for better tips.

# **Create month and day columns**

# In[30]:


# Create a month column
#Month column was already created, but the code would be
df['month_name'] = df['tpep_pickup_datetime'].dt.month_name()

# Create a day column 
# I assume it is a day of the week, not the date
df['day'] = df['tpep_pickup_datetime'].dt.day_name()
df.head()


# **Plot total ride count by month**
# 
# Begin by calculating total ride count by month.

# In[31]:


# Get total number of rides for each month
monthly_rides = df.groupby('month_name').size()
monthly_rides


# Reorder the results to put the months in calendar order.

# In[33]:


# Reorder the monthly ride list so months go in order
month_order = ['January', 'February', 'March', 'April', 'May', 'June', 'July',
         'August', 'September', 'October', 'November', 'December']

monthly_rides = monthly_rides.reindex(index=month_order)
monthly_rides


# In[34]:


# Show the index
monthly_rides.index


# In[39]:


# Create a bar plot of total rides per month
plt.bar(data=monthly_rides, x=monthly_rides.index, height=monthly_rides)
plt.title('Total Rides per Month')
plt.xlabel('Month')
plt.ylabel('Total Rides')
plt.xticks(rotation=45)
plt.show()


# Service use seems to be slightly higher during the last part of the cold season, but its' significance is to be evaluated.

# **Plot total ride count by day**
# 
# Repeat the above process, but now calculate the total rides by day of the week.

# In[48]:


# Repeat the above process, this time for rides by day
daily_rides = df.groupby('day').size()
daily_rides = daily_rides.sort_values(ascending=False)
daily_rides


# In[49]:


# Create bar plot for ride count by day
day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
daily_rides = daily_rides.reindex(index=day_order)
plt.bar(data=daily_rides, x=daily_rides.index, height=daily_rides)
plt.title('Rides per Day of the Week')
plt.xlabel('Day of the Week')
plt.ylabel('N of rides')
plt.xticks(rotation=45)
plt.show()


# Service use seems to be higher Wednesday through Saturday, diminishing Sunday and Monday

# **Plot total revenue by day of the week**
# 
# Repeat the above process, but now calculate the total revenue by day of the week.

# In[61]:


# Repeat the process, this time for total revenue by day
daily_revenue = df['total_amount'].groupby(by=df['day']).size()
day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
daily_revenue = daily_revenue.sort_values(ascending=False)
daily_revenue = daily_revenue.reindex(index=day_order)

daily_revenue


# In[62]:


# Create bar plot of total revenue by day
plt.bar(data=daily_revenue, x=daily_revenue.index, height=daily_revenue)
plt.title('Total revenue per day')
plt.ylabel('Total Revenue (sum)')
plt.xlabel('Day of the Week')
plt.xticks(rotation=45)
plt.show()


# It is clear that day with more trips result in more revenue.

# **Plot total revenue by month**

# In[75]:


# Repeat the process, this time for total revenue by month
monthly_rev = df.groupby(by='month_name').sum('total_amount') #Group the total revenue by month
monthly_rev = monthly_rev.sort_values('total_amount', ascending=False) #Sort it from max to min

#The following variable was previously defined but it left here again in case someone does not run previous cells
month_order = ['January', 'February', 'March', 'April', 'May', 'June', 'July',
         'August', 'September', 'October', 'November', 'December']

monthly_rev = monthly_rev.reindex(index=month_order)


# In[76]:


# Create a bar plot of total revenue by month
plt.figure(figsize=(12,6))
plt.bar(data=monthly_rev, x=monthly_rev.index, height='total_amount')


# #### Scatter plot

# You can create a scatterplot in Tableau Public, which can be easier to manipulate and present. If you'd like step by step instructions, you can review the following link. Those instructions create a scatterplot showing the relationship between total_amount and trip_distance. Consider adding the Tableau visualization to your executive summary, and adding key insights from your findings on those two variables.

# [Tableau visualization guidelines](https://docs.google.com/document/d/1pcfUlttD2Y_a9A4VrKPzikZWCAfFLsBAhuKuomjcUjA/template/preview)

# **Plot mean trip distance by drop-off location**

# In[30]:


# Get number of unique drop-off location IDs
df.groupby('DOLocationID').size()


# In[82]:


# Calculate the mean trip distance for each drop-off location
do_loc = df.groupby('DOLocationID', as_index=False)['trip_distance'].mean().copy()
do_loc.head()
# Sort the results in descending order by mean trip distance
do_loc_sort = do_loc.sort_values(by='trip_distance', ascending=False)
do_loc_sort['DOLocationID'] = do_loc_sort['DOLocationID'].astype(str)
do_loc_sort.head()

#Lets limit the distance to see the top locations. We will focus on trip avobe 10 miles.

do_loc_top = do_loc_sort[do_loc_sort['trip_distance']>10]


# In[83]:


# Create a bar plot of mean trip distances by drop-off location in ascending order by distance
plt.figure(figsize=(16,6))
plt.bar(data=do_loc_top, x='DOLocationID', height='trip_distance')
plt.xlabel('Location')
plt.ylabel('Trip Distance (miles)')
plt.title('Distance of Trip by Location')
plt.xticks(rotation=45)
plt.show()


# We can appreciate that some location recieve commuters from far places.

# ## BONUS CONTENT
# 
# To confirm your conclusion, consider the following experiment:
# 1. Create a sample of coordinates from a normal distribution&mdash;in this case 1,500 pairs of points from a normal distribution with a mean of 10 and a standard deviation of 5
# 2. Calculate the distance between each pair of coordinates 
# 3. Group the coordinates by endpoint and calculate the mean distance between that endpoint and all other points it was paired with
# 4. Plot the mean distance for each unique endpoint

# In[ ]:


#BONUS CONTENT

#1. Generate random points on a 2D plane from a normal distribution
#==> ENTER YOUR CODE HERE

# 2. Calculate Euclidean distances between points in first half and second half of array
#==> ENTER YOUR CODE HERE

# 3. Group the coordinates by "drop-off location", compute mean distance
#==> ENTER YOUR CODE HERE

# 4. Plot the mean distance between each endpoint ("drop-off location") and all points it connected to
#==> ENTER YOUR CODE HERE


# **Histogram of rides by drop-off location**

# First, check to whether the drop-off locations IDs are consecutively numbered. For instance, does it go 1, 2, 3, 4..., or are some numbers missing (e.g., 1, 3, 4...). If numbers aren't all consecutive, the histogram will look like some locations have very few or no rides when in reality there's no bar because there's no location. 

# In[ ]:


# Check if all drop-off locations are consecutively numbered
#==> ENTER YOUR CODE HERE


# To eliminate the spaces in the historgram that these missing numbers would create, sort the unique drop-off location values, then convert them to strings. This will make the histplot function display all bars directly next to each other. 

# In[ ]:


#==> ENTER YOUR CODE HERE
# DOLocationID column is numeric, so sort in ascending order
#==> ENTER YOUR CODE HERE

# Convert to string
#==> ENTER YOUR CODE HERE

# Plot
#==> ENTER YOUR CODE HERE


# <img src="images/Execute.png" width="100" height="100" align=left>
# 
# ## PACE: Execute 
# 
# Consider the questions in your PACE Strategy Document to reflect on the Execute stage.

# ### Task 4a. Results and evaluation
# 
# Having built visualizations in Tableau and in Python, what have you learned about the dataset? What other questions have your visualizations uncovered that you should pursue? 
# 
# ***Pro tip:*** Put yourself in your client's perspective, what would they want to know? 
# 
# Use the following code fields to pursue any additional EDA based on the visualizations you've already plotted. Also use the space to make sure your visualizations are clean, easily understandable, and accessible. 
# 
# ***Ask yourself:*** Did you consider color, contrast, emphasis, and labeling?
# 
# 

# I did consider color, contrast, emphasis an labeling when required. Given the improtance of most of the visualizations, only a few were considered to present to the stakeholder. Namely, a visualization made in Tableau; a scatterplot of trip distance vs trip cost, where outlier values were empahsized with an adequate pallette for color-blind people.
# 
# I have learned ...
# - How to get a general idea of my dataset.
# - How to check for NULL values, mistakes and input errors.
# - How to perform and valuidate datatype changes.
# - To validate my data after modifications.
# - How to evaluate the importance of variables for my analysis.
# - To structure data.
# - To visualize data in Tableau and Pyhton (matplotlib and seaborn).
# 
# My other questions are ...
# - Are there locations that are more frequenlty associated with each other? (I resolved this with a heatmap in Tableau).
# - Are there locations that have higher revenue associated?
# - Why are there points that go so far beyond whats expected? Are they all input mistakes? Are those values from the same vendor?
# - How can I make sense of the fact that the tips recorded by one of the vendors is consistently higher?
# 
# 
# My client would likely want to know ... 
# - What values that are found inside the dataset should be removed to have a cohesive dataset for further analysis.
# - Why those values should be removed.
# - Trends in quarterly, monthly, day-of-the-month and day-of-the-week timeframes in order to have a general sense of the dynamics of revenue and service use.
# 

# In[ ]:


#==> ENTER YOUR CODE HERE


# In[ ]:


#==> ENTER YOUR CODE HERE


# ### Task 4b. Conclusion
# *Make it professional and presentable*
# 
# You have visualized the data you need to share with the director now. Remember, the goal of a data visualization is for an audience member to glean the information on the chart in mere seconds.
# 
# *Questions to ask yourself for reflection:*
# Why is it important to conduct Exploratory Data Analysis? Why are the data visualizations provided in this notebook useful?
# 

# 
# EDA is important because ... 
# It allows you to iterate through a series of steps that clarify the dataset, structure it around a clear objective, clean errors, and confirm that data quality is sufficient to answer the stakeholders' questions.
# 
# 
# Visualizations helped me understand ..
# Which data points could cause problems when applying the dataset to the stakeholders' goals, as well as the main patterns driving the data and how useful they are for answering those questions.

# You’ve now completed professional data visualizations according to a business need. Well done! 

# **Congratulations!** You've completed this lab. However, you may not notice a green check mark next to this item on Coursera's platform. Please continue your progress regardless of the check mark. Just click on the "save" icon at the top of this notebook to ensure your work has been logged.
