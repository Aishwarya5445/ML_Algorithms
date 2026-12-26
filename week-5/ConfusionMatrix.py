import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix
from sklearn.metrics import ConfusionMatrixDisplay

# Actual and predicted values
actual = [0, 1, 0, 1, 0, 1, 0, 1]
predicted = [0, 1, 1, 1, 0, 0, 0, 1]

# Create confusion matrix
cm = confusion_matrix(actual, predicted)

# Display confusion matrix
display = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=['Cat', 'Dog'])

display.plot(cmap='Blues', values_format='d', colorbar=True)

plt.title("Confusion Matrix")
plt.xlabel("Predicted Values")
plt.ylabel("Actual Values")
plt.show()