import torch
import torch.nn.functional as F
import matplotlib.pyplot as plt

x = torch.linspace(-5, 5, 100)

plt.figure(figsize=(6,4))
plt.plot(x, F.relu(x), label='ReLU')
plt.plot(x, torch.sigmoid(x), label='Sigmoid')
plt.plot(x, torch.tanh(x), label='Tanh')
plt.legend()
plt.title('Activation Functions')
plt.grid(True)
plt.show()
