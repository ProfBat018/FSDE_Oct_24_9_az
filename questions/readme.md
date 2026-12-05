
# Questions:
 1.What is tensor
 2.difference between tensor and numpy array 
 3. why do we need activations functions and what is the difference between them ? 

# Answers: 
1. Tensors are a specialized data structure that are very similar to arrays and matrices. In PyTorch, we use tensors to encode the inputs and outputs of a model, as well as the model’s parameters.
2. In fact, tensors and NumPy arrays can often share the same underlying memory, eliminating the need to copy data
3. A neural network needs an activation because several linear layers in a row are still one straight line. The activation adds a bend, so the network can fit curves. Linear passes `x` through unchanged. ReLU keeps positive values and zeros the rest, so the fit is made of straight pieces. Tanh squashes every input into (-1, 1) and is smooth, so it follows a wave like `sin(x)` closely. Run `questions/q3_activations.py`.
```python
import torch
import torch.nn as nn
import matplotlib.pyplot as plt

# A stack of linear layers with no activation is still one straight line.
# ReLU and tanh add a bend, so the same network can fit a curve like sin(x).

torch.manual_seed(0)

x = torch.linspace(-3, 3, 200).unsqueeze(1)
y = torch.sin(x)
grid = torch.linspace(-5, 5, 200)


def make_net(activation):
    return nn.Sequential(
        nn.Linear(1, 16),
        activation,
        nn.Linear(16, 1),
    )


def train(model, steps=600):
    opt = torch.optim.Adam(model.parameters(), lr=0.05)
    loss_fn = nn.MSELoss()
    for _ in range(steps):
        loss = loss_fn(model(x), y)
        opt.zero_grad()
        loss.backward()
        opt.step()
    return loss.item()


activations = {
    "linear": nn.Identity(),
    "relu": nn.ReLU(),
    "tanh": nn.Tanh(),
}

fig, axes = plt.subplots(1, 2, figsize=(10, 4))

axes[0].plot(grid.numpy(), grid.numpy(), label="linear")
axes[0].plot(grid.numpy(), torch.relu(grid).numpy(), label="relu")
axes[0].plot(grid.numpy(), torch.tanh(grid).numpy(), label="tanh")
axes[0].axhline(0, color="gray", linewidth=0.5)
axes[0].axvline(0, color="gray", linewidth=0.5)
axes[0].set_title("The functions")
axes[0].set_xlabel("x")
axes[0].legend()
axes[0].grid(True, alpha=0.3)

axes[1].plot(x.numpy(), y.numpy(), "k--", label="target sin(x)")
for name, activation in activations.items():
    model = make_net(activation)
    loss = train(model)
    with torch.no_grad():
        pred = model(x)
    print(f"{name}: loss = {loss:.4f}")
    axes[1].plot(x.numpy(), pred.numpy(), label=f"{name}  loss={loss:.3f}")

axes[1].set_title("Fit of sin(x)")
axes[1].set_xlabel("x")
axes[1].legend()
axes[1].grid(True, alpha=0.3)

plt.tight_layout()
plt.show()
import matplotlib.pyplot as plt

# A stack of linear layers with no activation is still one straight line.
# ReLU and tanh add a bend, so the same network can fit a curve like sin(x).

torch.manual_seed(0)

x = torch.linspace(-3, 3, 200).unsqueeze(1)
y = torch.sin(x)
grid = torch.linspace(-5, 5, 200)


def make_net(activation):
    return nn.Sequential(
        nn.Linear(1, 16),
        activation,
        nn.Linear(16, 1),
    )


def train(model, steps=600):
    opt = torch.optim.Adam(model.parameters(), lr=0.05)
    loss_fn = nn.MSELoss()
    for _ in range(steps):
        loss = loss_fn(model(x), y)
        opt.zero_grad()
        loss.backward()
        opt.step()
    return loss.item()


activations = {
    "linear": nn.Identity(),
    "relu": nn.ReLU(),
    "tanh": nn.Tanh(),
}

fig, axes = plt.subplots(1, 2, figsize=(10, 4))

axes[0].plot(grid.numpy(), grid.numpy(), label="linear")
axes[0].plot(grid.numpy(), torch.relu(grid).numpy(), label="relu")
axes[0].plot(grid.numpy(), torch.tanh(grid).numpy(), label="tanh")
axes[0].axhline(0, color="gray", linewidth=0.5)
axes[0].axvline(0, color="gray", linewidth=0.5)
axes[0].set_title("The functions")
axes[0].set_xlabel("x")
axes[0].legend()
axes[0].grid(True, alpha=0.3)

axes[1].plot(x.numpy(), y.numpy(), "k--", label="target sin(x)")
for name, activation in activations.items():
    model = make_net(activation)
    loss = train(model)
    with torch.no_grad():
        pred = model(x)
    print(f"{name}: loss = {loss:.4f}")
    axes[1].plot(x.numpy(), pred.numpy(), label=f"{name}  loss={loss:.3f}")

axes[1].set_title("Fit of sin(x)")
axes[1].set_xlabel("x")
axes[1].legend()
axes[1].grid(True, alpha=0.3)

plt.tight_layout()
plt.show()
```


