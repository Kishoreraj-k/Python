import matplotlib.pyplot as plt
state=["Karanataka","Tamilnadu","Andhra pradesh","Kerala","Maharashtra"]
population=[75,85,88,90,95]
# plot line graph 
plt.figure(figsize=(10,4))
plt.subplot(1,2,1)
plt.plot(state, population, marker='o',color='blue',linestyle='-')
plt.title("populatinon of five states - line graph")
plt.xlabel("State")
plt.ylabel("Population")
plt.grid(True)
# plot bar chart
plt.subplot(1,2,2)
plt.bar(state,population,color='green')
plt.title("populatinon of five states - bar graph")
plt.xlabel("state")
plt.ylabel("Population")
plt.tight_layout
plt.show()