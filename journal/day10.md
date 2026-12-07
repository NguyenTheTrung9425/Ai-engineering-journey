Vì sao Causal Masking đặt -np.inf chứ không đặt 0 trước Softmax?:
 - Vì 𝑒^0 = 1 (sau Softmax vẫn có xác suất > 0 → vẫn bị lộ tương lai!).- Còn 𝑒^−∞ = 0 → sau Softmax, toàn bộ góc trên biến mất hoàn toàn về 0.000

 ## Vì sao video 3Blue1Brown che góc dưới-trái còn code Q @ K.T che góc trên-phải?

  - Nhớ: K sinh ra để trả lời Q, nếu Q hỏi K mà K nhìn trước đáp án thì như cheat


  ## Block_size và batch_size trong 25 phút đầu Karpathy là gì?
Block_size là số token tối đa trong 1 đoạn mà mô hình nhìn cùng lúc để đoán token tiếp theo.
batch_size là số lượng đoạn độc lập mà GPU xử lý song song cùng lúc trong 1 lượt huấn luyện (1 lần đi xuôi tính lỗi forward + đi ngược cập nhật trọng số backward)

