import torch
import torch.nn.functional as F
import matplotlib.pyplot as plt

# 1️⃣ Temperatures from -10°C to +35°C
x = torch.linspace(-10, 35, 100)

# 2️⃣ Apply ReLU (simulate sales curve)
sales = F.relu(x - 0) * 50  # zero sales until 0°C, then linear growth

# 3️⃣ Plot
plt.figure(figsize=(7,4))
plt.plot(x, sales, color='orange', linewidth=2)
plt.axvline(0, color='gray', linestyle='--')
plt.title('Ice Cream Sales vs Temperature (ReLU Behavior)')
plt.xlabel('Temperature (°C)')
plt.ylabel('Sales (AED)')
plt.grid(True)
plt.show()
