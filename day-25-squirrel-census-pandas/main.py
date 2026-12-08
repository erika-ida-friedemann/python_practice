# with open ("weather_data.csv") as csvfile:
#    data = csvfile.readlines()
#    print(data)

import pandas


data = pandas.read_csv("2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")
#print(type(data))
cinnamon = 0
black = 0
gray = 0

color_list = data["Primary Fur Color"].to_list()

for i in color_list:
    if i == "Cinnamon":
        cinnamon += 1
    elif i == "Black":
        black += 1
    elif i == "Gray":
        gray += 1

#create a data frame
data_dict = {
    "colors": ["Cinnamon", "Black", "Gray"],
    "numbers": [cinnamon, black, gray]}

color_data = pandas.DataFrame(data_dict)
print(color_data)



#data_dict= data.to_dict()


#temp_list = data["temp"].to_list()


#average_temp = statistics.mean(temp_list)


#max_temp = max(temp_list)


#print(data.condition)

#print(data[data.day == "Monday"])

#print(data[data.temp == max_temp])

monday = data[data.day == "Monday"]
print(monday.condition)






