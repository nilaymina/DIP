import cv2
import matplotlib.pyplot as plt

resim = cv2.imread("biber.jpg")
gray = cv2.cvtColor(resim, cv2.COLOR_BGR2GRAY)

orb = cv2.ORB_create()
keypoints, descriptors = orb.detectAndCompute(gray, None)

result = cv2.drawKeypoints(
    gray,
    keypoints,
    None,
    color=(0, 255, 0),
    flags=cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS
)

print("Bulunan ozellik sayisi:", len(keypoints))

plt.figure(figsize=(10, 5))

plt.subplot(1, 2, 1)
plt.imshow(gray, cmap="gray")
plt.title("Orijinal Resim")
plt.axis("off")

plt.subplot(1, 2, 2)
plt.imshow(result, cmap="gray")
plt.title("ORB Ozellikleri")
plt.axis("off")

plt.show()