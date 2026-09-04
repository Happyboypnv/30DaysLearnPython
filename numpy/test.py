import numpy as np

# Tạo một ma trận 40x40 (chứa 1600 phần tử số 0)
Z = np.zeros((40, 40))

print("1. TRƯỚC KHI SET (Mặc định bị rút gọn):")
print(Z)

print("\n-----------------------------------\n")

print("2. SAU KHI SET (In ra toàn bộ):")
# Gỡ bỏ giới hạn in ấn
np.set_printoptions(threshold=float("inf"))
print(Z)
