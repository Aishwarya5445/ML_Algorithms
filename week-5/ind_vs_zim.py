import matplotlib.pyplot as plt
overs=[1,2,3,4,5,6,7,8,9,10]
indFOW=[0,3,8,13,15,58,69,90,105,125]
zimFOW=[0,7,10,50,61,72,83,94,97,126]

plt.figure("IND vs ZIM -oth ODI")
plt.scatter(zimFOW,overs, color="red", marker="o",label="zim")
plt.plot(zimFOW,overs, color="red", marker="o")

plt.scatter(indFOW,overs, color="blue", marker="o",label="ind")
plt.plot(indFOW,overs, color="blue", marker="o")

plt.xlabel("runs")
plt.ylabel("overs")


plt.title("INDIA VS ZIMBAMBWE",fontsize=16,fontname="Times New Roman",fontweight="bold",color="green")
plt.legend(loc="upper left")

plt.show()
