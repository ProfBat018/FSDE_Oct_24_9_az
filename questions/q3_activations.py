import torch
import torch.nn as nn
import matplotlib.pyplot as plt

# A stack of linear layers with no activation is still one straight line.
# ReLU and tanh add a bend, so the same network can fit a curve like sin(x).

torch.manual_seed(0)

x = torch.linspace(-3, 3, 200).unsqueeze(1) # space between -3 and 3 with 200 points
y = torch.sin(x) # sin function
# if we want to plot the sin function, we need to create a grid of points between -5 and 5 with 200 points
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

# Left: the three functions themselves
axes[0].plot(grid.numpy(), grid.numpy(), label="linear")
axes[0].plot(grid.numpy(), torch.relu(grid).numpy(), label="relu")
axes[0].plot(grid.numpy(), torch.tanh(grid).numpy(), label="tanh")
axes[0].axhline(0, color="gray", linewidth=0.5)
axes[0].axvline(0, color="gray", linewidth=0.5)
axes[0].set_title("The functions")
axes[0].set_xlabel("x")
axes[0].legend()
axes[0].grid(True, alpha=0.3)

# Right: same network, different activation, fitting sin(x)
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
