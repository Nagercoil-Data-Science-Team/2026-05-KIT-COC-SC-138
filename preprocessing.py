import cv2
import matplotlib.pyplot as plt
plt.rcParams['font.family'] = 'Times New Roman'
plt.rcParams['font.size'] = 18
plt.rcParams['font.weight'] = 'bold'
# ==========================================================
# LOAD IMAGES
# ==========================================================
original_path = "orginal.jpg"
yolo_path = "reconstruction(2).png"

img1 = cv2.imread(original_path)
img2 = cv2.imread(yolo_path)

if img1 is None or img2 is None:
    raise ValueError("❌ One of the images not found")

# ==========================================================
# CONVERT BGR → RGB (IMPORTANT FOR MATPLOTLIB)
# ==========================================================
img1 = cv2.cvtColor(img1, cv2.COLOR_BGR2RGB)
img2 = cv2.cvtColor(img2, cv2.COLOR_BGR2RGB)

# ==========================================================
# PLOT SIDE-BY-SIDE
# ==========================================================
plt.figure(figsize=(10, 5))

# Original Image
plt.subplot(1, 2, 1)
plt.imshow(img1)
plt.title("Original Image",fontweight="bold")
plt.axis("off")

# YOLO Output Image
plt.subplot(1, 2, 2)
plt.imshow(img2)
plt.title("Reconstruction Output",fontweight="bold")
plt.axis("off")

plt.tight_layout()
plt.savefig("Reconstruction.png",dpi=800)
plt.show()