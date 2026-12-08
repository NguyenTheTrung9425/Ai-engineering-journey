import torch
import torch.nn as nn
from torch.nn import functional as F

torch.manual_seed(42)

TEXT = """
Trăm năm trong cõi người ta,
Chữ tài chữ mệnh khéo là ghét nhau.
Trải qua một cuộc bể dâu,
Những điều trông thấy mà đau đớn lòng.
Lạ gì bỉ sắc tư phong,
Trời xanh quen thói má hồng đánh ghen.
Cảo thơm lần giở trước đèn,
Phong tình cổ lục còn truyền sử xanh.
""" * 20  # nhân bản để đủ dữ liệu tạo batch


chars = sorted(list(set(TEXT)))
vocab_size = len(chars)
stoi = {ch: i for i, ch in enumerate(chars)}
itos = {i: ch for i, ch in enumerate(chars)}
encode = lambda s: [stoi[c] for c in s]
decode = lambda l: ''.join([itos[i] for i in l])


data = torch.tensor(encode(TEXT), dtype=torch.long)
BATCH_SIZE = 16
BLOCK_SIZE = 8


def get_batch():
    """Lấy một batch ngẫu nhiên từ dữ liệu"""
    ix = torch.randint(len(data) - BLOCK_SIZE, (BATCH_SIZE,))
    x = torch.stack([data[i:i + BLOCK_SIZE] for i in ix])
    y = torch.stack([data[i + 1:i + BLOCK_SIZE + 1] for i in ix])
    return x, y


class BigramLanguageModel(nn.Module):
    def __init__(self, vocab_size):
        super().__init__()
        self.token_embedding_table = nn.Embedding(vocab_size, vocab_size)

    def forward(self, idx, targets=None):
        logits = self.token_embedding_table(idx)  # (B, T, C)
        if targets is None:
            loss = None
        else:
            B, T, C = logits.shape
            logits = logits.view(B * T, C)
            targets = targets.view(B * T)
            loss = F.cross_entropy(logits, targets)
        return logits, loss

    def generate(self, idx, max_new_tokens):
        for _ in range(max_new_tokens):
            logits, _ = self(idx)
            logits = logits[:, -1, :]
            probs = F.softmax(logits, dim=-1)
            idx_next = torch.multinomial(probs, num_samples=1)
            idx = torch.cat((idx, idx_next), dim=1)
        return idx


if __name__ == "__main__":
    model = BigramLanguageModel(vocab_size)
    start_ctx = torch.zeros((1, 1), dtype=torch.long)
    print("=== TRƯỚC KHI TRAIN (Chữ rác ngẫu nhiên) ===")
    print(decode(model.generate(start_ctx, max_new_tokens=100)[0].tolist()))
    optimizer = torch.optim.AdamW(model.parameters(), lr=1e-2)
    for step in range(2000):
        xb, yb = get_batch()
        logits, loss = model(xb, yb)
        optimizer.zero_grad(set_to_none=True)
        loss.backward()
        optimizer.step()
        if step % 100 == 0:
            print(f"Step {step}: loss = {loss.item():.4f}")
    print("=== SAU KHI TRAIN 2000 bước ===")
    print(decode(model.generate(start_ctx, max_new_tokens=150)[0].tolist()))