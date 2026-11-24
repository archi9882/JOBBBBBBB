#################################
"""1.
淺水方程是兩條式子：η 是水位，u 是流速
質量守恆：η_t + h·u_x = 0
動量守恆：u_t + g·η_x = 0
"""
"""2.
PINN 的做法是讓網路 net(t, x) 輸出 [η, u]。
把輸出代進上面兩條式子，左邊如果不是 0，差多少就是殘差（residual）。
訓練時把殘差壓到 0，網路就「學會」了物理。
所以 residual 要做的事就是算 η_t、η_x、u_t、u_x 這四個偏導，再組出兩個式子的左邊。
"""

"""3.
導數怎麼來：autograd
網路是一堆矩陣乘法加 tanh。
PyTorch 會記錄計算過程，之後可以對任何輸入反向求導。
用一個跟這張卡無關的例子：
a = torch.tensor([[1.0], [2.0]], requires_grad=True)
y = a ** 2
dy_da, = torch.autograd.grad(y, a, grad_outputs=torch.ones_like(y))
# dy_da 是 [[2.], [4.]]，也就是 2a

- requires_grad=True 就是告訴 PyTorch「我之後要對這個變數求導」。所以 t、x 要開這個。
- torch.autograd.grad(輸出, 輸入, grad_outputs=...) 回傳的是 tuple，所以後面要加 [0] 或像上面用 dy_da, 拆開。
- grad_outputs=ones_like(y) 是因為 y 有 N 個值，PyTorch 一次只能對標量求導。
給 1 就等於把 N 個值加總再求導。每個點的輸出只依賴它自己的輸入，所以結果剛好是每個點各自的導數。
- 它回傳的形狀跟輸入一樣，也就是 (N, 1)。
"""
"""4. 
為什麼要 detach() 再開 requires_grad_
requires_grad_(True) 會直接修改傳進來的 tensor。呼叫者可能還想用原本的 t、x，或者它們本身已經在別的計算圖裡。
t.detach() 會給你一份「從計算圖切開」的新 tensor，在它上面開 requires_grad_ 就不影響外面。
"""

"""
<輸出怎麼拆>
網路輸出是 (N, 2)，第 0 欄是 η，第 1 欄是 u。拆的時候要保持 (N, 1) 的形狀，這樣 grad 回傳的形狀才跟 t、x 對得上。可以查查 tensor 的切片方式，out[:, 0:1] 與 out[:, 0] 的形狀不一樣。

<次數>
grad 一次只對一個輸出、一個輸入。你要的是 η 對 t、η 對 x、u 對 t、u 對 x，一共 4 次呼叫。不需要二階導，所以也不需要 create_graph=True。不過卡 40 之後訓練時，損失會對網路權重求導，那時殘差必須保留計算圖，所以現在先用 create_graph=True 是對的，留著就好。

<h 為什麼可以是 tensor>
卡 40 要把 h 當成可學習參數。只要你在式子裡直接用 h * u_x，不要對 h 做 float(h) 或 .item()，梯度就會自動傳回 h。
下一步：先把輸出層改成 2 維，再依照上面的步驟重寫 residual。寫完跑 check 35。卡在哪一步就問我那一步。
"""

#################################

import torch

class Net(torch.nn.Module ):
    def __init__(self, width=32, depth=3):
        super().__init__()
        self.input_layer = torch.nn.Linear(2, width)
        self.hidden_layers = torch.nn.ModuleList(
            [torch.nn.Linear(width, width) for _ in range(depth)]
        )
        self.output_layer = torch.nn.Linear(width, 2)

    def forward(self, t_x):
        x = torch.tanh(self.input_layer(t_x))
        for layer in self.hidden_layers:
            x = torch.tanh(layer(x))
        return self.output_layer(x)

def residual(net, t, x, g=1.0, h=1.0):
    # 1. 先把 t、x detach() 再開 requires_grad_，避免影響外面
    t = t.detach().requires_grad_(True)
    x = x.detach().requires_grad_(True)

    # 2. 網路輸出 (N, 2)，第 0 欄是 η，第 1 欄是 u
    out = net(torch.cat([t, x], dim=1))
    eta = out[:, 0:1]
    u = out[:, 1:2]

    # 3. 計算偏導數
    eta_t, = torch.autograd.grad(eta, t, grad_outputs=torch.ones_like(eta), create_graph=True)
    eta_x, = torch.autograd.grad(eta, x, grad_outputs=torch.ones_like(eta), create_graph=True)
    u_t, = torch.autograd.grad(u, t, grad_outputs=torch.ones_like(u), create_graph=True)
    u_x, = torch.autograd.grad(u, x, grad_outputs=torch.ones_like(u), create_graph=True)

    # 4. 組成殘差
    res_mass = eta_t + h * u_x
    res_momentum = u_t + g * eta_x

    return res_mass, res_momentum
    