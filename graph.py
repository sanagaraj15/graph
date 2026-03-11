import matplotlib.pyplot as plt
import numpy as np

x=[1,2,3,4,5]
y=[10,20,30,40,50]

plt.figure()
plt.plot(x,y,color="red",marker="o")
plt.annotate(
    "Highest",
    xy=(5,50),
    xytext=(3,35),
    arrowprops=dict(facecolor="yellow")
)
plt.title("Line Graph")
plt.show()


plt.figure()
plt.bar(x,y,color="green")
plt.title("Bar Chart")
plt.show()


plt.figure()
labels=["A","B","C","D","E"]
plt.pie(y,labels=labels,autopct="%1.1f%%")
plt.title("Pie Chart")
plt.show()


data=np.random.randn(100)
plt.figure()
plt.hist(data,bins=10,color="blue")
plt.title("Histogram")
plt.show()


plt.figure()
plt.scatter(x,y,color="purple")
plt.title("Scatter Plot")
plt.show()


plt.figure()
plt.fill_between(x,y,color="orange")
plt.title("Area Chart")
plt.show()


plt.figure()
plt.step(x,y,color="brown")
plt.title("Step Plot")
plt.show()


plt.figure()
plt.stem(x,y)
plt.title("Stem Plot")
plt.show()


plt.figure()
plt.boxplot(data)
plt.title("Box Plot")
plt.show()


plt.figure()
plt.barh(x,y,color="cyan")
plt.title("Horizontal Bar Chart")
plt.show()