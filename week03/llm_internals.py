import numpy as np
import tiktoken

def demo_tokenizer():
    enc = tiktoken.get_encoding("cl100k_base")
    en_text = "I want to become a professional AI Engineer."
    vi_text = "Tôi muốn trở thành một Kỹ sư AI chuyên nghiệp."

    en_tokens = enc.encode(en_text)
    vi_tokens = enc.encode(vi_text)
    print("=== Thí nghiệm 1: TOKENIZER ===")
    print(f"English text: ({len(en_tokens)} tokens): {en_tokens}")
    print(f"Vietnamese text: ({len(vi_tokens)} tokens): {vi_tokens}")




def softmax(x: np.ndarray) ->  np.ndarray:

    """Chuyển logits từng hàng thành xác suất (tổng mỗi hàng = 1.0)"""
    exp_x = np.exp(x - np.max(x, axis=-1, keepdims=True))
    return exp_x / exp_x.sum(axis=-1, keepdims=True)


def self_attention(Q: np.ndarray, K: np.ndarray, V: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Tính self-attention"""
    d_k = K.shape[-1]
    scores = (Q @ K.T) / np.sqrt(d_k)
    weights = softmax(scores)
    output = weights @ V
    return output, weights


def causal_self_attention(Q: np.ndarray, K: np.ndarray, V: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    T = Q.shape[0]
    d_k = K.shape[-1]
    score = (Q @ K.T) / np.sqrt(d_k)
    # Tạo ma trận mask tam giác trên để đảm bảo causal attention
    mask = np.triu(np.ones((T, T)), k=1).astype(bool)
    score = np.where(mask, -np.inf, score)  # Đặt các giá trị bị mask thành -inf
    weights = softmax(score)
    output = weights @ V
    return output, weights

if __name__ == "__main__":
    demo_tokenizer()
    print("\n=== THÍ NGHIỆM 2: SELF-ATTENTION ===")
    # Giả lập 3 từ (3 token), mỗi từ có vector 4 chiều (d_k = 4)
    np.random.seed(42)
    Q = np.random.randn(3, 4)
    K = np.random.randn(3, 4)
    V = np.random.randn(3, 4)
    o1,w1 = self_attention(Q, K, V)
    o2,w2 = causal_self_attention(Q, K, V)
    
    print("Ma trận trọng số Attention (tổng mỗi hàng phải bằng 1.0):")
    print(np.round(w1, 3))
    print("Tổng mỗi hàng:", np.round(w1.sum(axis=-1), 3))
    print("Kích thước Output:", o1.shape)
    print("\nMa trận trọng số Causal Self-Attention (tổng mỗi hàng phải bằng 1.0):")
    print(np.round(w2, 3))
    print("Tổng mỗi hàng:", np.round(w2.sum(axis=-1), 3))
    print("Kích thước Output:", o2.shape)