from datetime import date

import matplotlib.pyplot as plt

import requests 


def get_data():
    """Retrieve the data we will be working with."""
    response = requests.get(
        "https://earthquake.usgs.gov/fdsnws/event/1/query.geojson",
        params={
            "starttime": "1918-10-11",
            "endtime": "2018-10-11",
            "minlatitude": "50.008",
            "maxlatitude": "58.723",
            "minlongitude": "-9.756",
            "maxlongitude": "1.67",
            "minmagnitude": "1",
            "orderby": "time-asc"
        }
    )

    response.raise_for_status()
    return response.json()


def get_year(earthquake):
    """Extract the year in which an earthquake happened."""
    timestamp = earthquake['properties']['time']
    # The time is given in a strange-looking but commonly-used format.
    # To understand it, we can look at the documentation of the source data:
    # https://earthquake.usgs.gov/data/comcat/index.php#time
    # Fortunately, Python provides a way of interpreting this timestamp:
    # (Question for discussion: Why do we divide by 1000?)
    year = date.fromtimestamp(timestamp/1000).year
    return year


def get_magnitude(earthquake):
    """Retrive the magnitude of an earthquake item."""
    return earthquake['properties']['mag']


# This is function you may want to create to break down the computations,
# although it is not necessary. You may also change it to something different.
def get_magnitudes_per_year(earthquakes):
    """Retrieve the magnitudes of all the earthquakes in a given year.
    
    Returns a dictionary with years as keys, and lists of magnitudes as values.
    """
    magnitudes_per_year = {}

    for earthquake in earthquakes:
        year = get_year(earthquake)
        magnitude = get_magnitude(earthquake)

        if year not in magnitudes_per_year:
            magnitudes_per_year[year] = []

        magnitudes_per_year[year].append(magnitude)

    return magnitudes_per_year



def plot_average_magnitude_per_year(earthquakes):
    magnitudes = get_magnitudes_per_year(earthquakes)

    years = sorted(magnitudes.keys())

    averages = [
        sum(magnitudes[year]) / len(magnitudes[year])
        for year in years
    ]

    plt.plot(years, averages)

    plt.xlabel("Year")
    plt.ylabel("Average Earthquake Magnitude")
    plt.title("Average Earthquake Magnitude Per Year")

    plt.savefig("average_magnitude_per_year.png")
    plt.show()


def plot_number_per_year(earthquakes):
    
    """Plot the number of earthquakes recorded per year."""

    earthquake_counts = {}

    for earthquake in earthquakes:
        year = get_year(earthquake)

        if year not in earthquake_counts:
            earthquake_counts[year] = 0

        earthquake_counts[year] += 1

    years = sorted(earthquake_counts.keys())
    counts = [earthquake_counts[year] for year in years]

    plt.plot(years, counts)

    plt.xlabel("Year")
    plt.ylabel("Number of Earthquakes")
    plt.title("Number of Earthquakes Per Year")

    plt.savefig("earthquake_frequency_per_year.png")
    plt.show()




# Get the data we will work with
quakes = get_data()['features']

# Plot the results - this is not perfect since the x axis is shown as real
# numbers rather than integers, which is what we would prefer!
plot_number_per_year(quakes)
plt.clf()  # This clears the figure, so that we don't overlay the two plots
plot_average_magnitude_per_year(quakes)