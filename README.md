# API-INTEGRATION-AND-DATA-VISUALIZATION

*COMPANY*: CODTECH IT SOLUTIONS

*NAME*: Fardin Islam

*INTERN ID*: CTIS3236

*DOMAIN*: PYTHON PROGRAMMING

*DURATION*: 4 WEEKS

*MENTOR*: NEELA SANTOSH

*DESCRIPTION*: This Python program is designed to fetch real-time weather data for a user-specified city using the OpenWeatherMap API and then visualize the collected data using a bar graph with Matplotlib. It combines API communication, JSON data handling, user input, and data visualization into a single, easy-to-understand script, making it suitable for beginners learning about APIs and Python-based data visualization.

The program begins by importing two essential Python libraries: requests and matplotlib.pyplot. The requests library is used to send HTTP requests to the OpenWeatherMap server and retrieve weather data, while matplotlib.pyplot is used to create and display graphical representations of the data. These libraries are commonly used in Python for web data access and plotting purposes.

Next, the program defines an API key, which is required to authenticate requests made to the OpenWeatherMap API. This key uniquely identifies the user and allows access to the weather service. Without a valid API key, the API would reject the request. The key is stored in a variable so it can be easily reused in the API URL.

The program then prompts the user to enter the name of a city using the input() function. This makes the program interactive, allowing it to fetch weather data for any city specified by the user rather than being hardcoded for a single location. The entered city name is stored in a variable and later inserted into the API request URL.

After receiving the city name, the program constructs the API request URL using Python’s formatted string feature (f-strings). The URL includes the city name, country code (IN for India), the API key, and a parameter to request temperature data in metric units (Celsius). This ensures the weather values are displayed in a format familiar to most users.

The program then sends an HTTP GET request to the OpenWeatherMap server using requests.get(). The response received from the server is in JSON format, which is converted into a Python dictionary using the .json() method. The full JSON response is printed to the console, which is useful for debugging and understanding the structure of the data returned by the API.

From this JSON data, the program extracts key weather parameters such as temperature, feels-like temperature, humidity, wind speed, and atmospheric pressure. These values are accessed using dictionary keys that match the structure of the API response. Each extracted value is stored in a separate variable for later use.

The extracted weather data is then organized into two lists: one for labels and one for corresponding values. These lists are used to create a bar graph. The labels describe each weather parameter, while the values list contains the actual numerical data fetched from the API.

Using Matplotlib, the program creates a bar chart that visually represents the weather conditions of the selected city. Each bar corresponds to a specific weather parameter. The program also adds text labels on top of each bar to display the exact numerical value, improving readability and clarity.

Finally, a title is added to the graph, dynamically including the city name entered by the user. The graph is then displayed using plt.show(). This visualization allows users to quickly compare different weather parameters at a glance, making the data easier to understand than raw numbers alone.

*OUTPUT*:
<img width="1920" height="1017" alt="Image" src="https://github.com/user-attachments/assets/72d80876-8ffb-42c6-bd28-fb698b0cfe09" />
