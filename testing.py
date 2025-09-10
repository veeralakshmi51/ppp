import folium
m=folium.Map(location=[20.5937,78.9629],zoom_start=5)
folium.Marker(location=[28.6139,77.2090],
              popup="Delhi- Capital of India",
              icon=folium.Icon(color="pink")).add_to(m)
m.save(r"D:\Python from Besant\map.html")
