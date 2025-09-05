import pandas as pd
import numpy as np

import glob

def main():

    all_data = []

    for i in glob.glob('temperatures/*.csv'):
        df = pd.read_csv(i)
        df_melt = df.melt(
                    id_vars=["STATION_NAME", "STN_ID", "LAT", "LON"],
                    value_vars=[
                        "January", "February", "March", "April", "May", "June",
                        "July", "August", "September", "October", "November", "December"
                    ],
                    var_name="Month",
                    value_name="Temperature"
                )
        all_data.append(df_melt)
    AD = pd.concat(all_data, ignore_index = True)

    Summer = AD[AD['Month'].isin(['January', 'February', 'December'])]
    Autumn = AD[AD['Month'].isin(['March', 'April', 'May'])]
    Winter = AD[AD['Month'].isin(['June', 'July', 'August'])]
    Spring = AD[AD['Month'].isin(['September', 'October', 'November'])]

    avg_temperature = 'Summer: '+ str(np.round(Summer['Temperature'].mean(), 1)) + '°C\nAutumn: '+ str(np.round(Autumn['Temperature'].mean(), 1))+ '°C\nWinter: '+ str(np.round(Winter['Temperature'].mean(), 1))+ '°C\nSpring: '+ str(np.round(Spring['Temperature'].mean(), 1))+'°C'
    with open("average_temp.txt", "w") as file:
            file.write(avg_temperature)
    print("Average temperature per season save as average_temp.txt")

    stations = AD['STATION_NAME'].unique()

    max_temps = AD.groupby("STATION_NAME")["Temperature"].max()
    min_temps = AD.groupby("STATION_NAME")["Temperature"].min()
    ranges = max_temps - min_temps

    max_range = ranges.max()
    largest_stations = ranges[ranges == max_range]

    for station in largest_stations.index:
        range_temp = f"Station {station}: Range {max_range:.1f}°C (Max: {max_temps[station]:.1f}°C, Min: {min_temps[station]:.1f}°C)"
      
    with open("largest_temp_range_station.txt", "w") as file:
            file.write(range_temp)
    print("Largest temperature range saved as largest_temp_range_station.txt")

    std = AD.groupby("STATION_NAME")["Temperature"].std()

    max_range = std.max()
    largest_stations = std[std == max_range]

    for station in largest_stations.index:
        variable_statio_1 = f"Most Variable: Station {station}: StdDev {max_range:.1f}°C"

    max_range = std.min()
    largest_stations = std[std == max_range]

    for station in largest_stations.index:
        variable_station_2 = f"Most Stable: Station {station}: StdDev {max_range:.1f}°C\n"

    variable = variable_station_2+ variable_statio_1

    with open("temperature_stability_stations.txt", "w") as file:
            file.write(variable)
    print("Standard deviation stability saved as temperature_stability_stations.txt")

if __name__ == "__main__":
    main()