import cv2

# Novruz frame şəkli
frame_path = "images/novruz_frame.png"

# Şəkli oxu
frame_img = cv2.imread(frame_path)

if frame_img is None:
    print("Frame şəkli tapılmadı:", frame_path)
    exit()

# Webcam aç
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Webcam açıla bilmədi.")
    exit()

# Novruz frame ölçüləri
frame_h, frame_w = frame_img.shape[:2]

# Ortadakı qara hissənin koordinatları
x = 135
y = 78
w = 387
h = 283

while True:
    ret, webcam = cap.read()
    if not ret:
        print("Webcam-dan görüntü alınmadı.")
        break

    # Webcam görüntüsünü güzgü effekti kimi çevir
    webcam = cv2.flip(webcam, 1)

    # Ortadakı sahəyə uyğun resize et
    webcam_resized = cv2.resize(webcam, (w, h))

    # Frame-in kopyasını yarat
    output = frame_img.copy()

    # Webcam görüntüsünü ortadakı hissəyə yerləşdir
    output[y:y+h, x:x+w] = webcam_resized

    # Pəncərədə göstər
    cv2.imshow("Novruz Camera Frame", output)

    key = cv2.waitKey(1) & 0xFF

    if key == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()