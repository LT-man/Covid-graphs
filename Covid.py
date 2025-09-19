import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.impute import SimpleImputer
covid = pd.read_csv("covid_data.csv")
print(covid.info())
covid = covid.drop(["Admin2"], axis = 1)
covid = covid.drop(["FIPS"], axis = 1)
covid = covid.drop(["Combined_Key"], axis = 1)
covid = covid.drop(["Unnamed"], axis = 1)
covid = covid.drop(["OBJECTID"], axis = 1)
print(covid.info())
covid["Province_State"].fillna("Missing",inplace = True)
SI = SimpleImputer(missing_values = np.nan, strategy = "mean")
Columns = ["Last_Update", "Lat", "Long_"]
covid[Columns] = SI.fit_transform(covid[Columns])
print(covid.info())
import plotly
import plotly.express as px
import plotly.graph_objects as go   
from plotly.subplots import make_subplots
#Top 10 most affected countries(Bubble Plot)
top10_confirmed = pd.DataFrame(covid.groupby("Country_Region")["Confirmed"].sum().nlargest(10).sort_values(ascending = False))
print(top10_confirmed)
fig1 = px.scatter(top10_confirmed, x = top10_confirmed.index, y = "Confirmed", size = "Confirmed", size_max = 120, color = top10_confirmed.index, title = "Top 10 Countries by Confirmed Cases")
fig1.write_html("top10C.html", auto_open = True)
#Top 10 most recovered countries(Bubble Plot)
top10_recovered = pd.DataFrame(covid.groupby("Country_Region")["Recovered"].sum().nlargest(10).sort_values(ascending = False))
print(top10_recovered)
fig1 = px.scatter(top10_recovered, x = top10_recovered.index, y = "Recovered", size = "Recovered", size_max = 120, color = top10_recovered.index, title = "Top 10 Countries by Comfirmed Recovered Cases")
fig1.write_html("top10R.html", auto_open = True)
#Top 10 most countries deaths(Bar Chart)
top10_deaths = pd.DataFrame(covid.groupby("Country_Region")["Deaths"].sum().nlargest(10).sort_values(ascending = False))
print(top10_deaths)
fig1 = px.bar(top10_deaths, x = top10_deaths.index, y = "Deaths", height = 1000, color = top10_deaths.index, title = "Top 10 Countries by Comfirmed Death Cases")
fig1.write_html("top10D.html", auto_open = True)