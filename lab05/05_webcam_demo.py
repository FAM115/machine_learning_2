import cv2
import numpy as np
import tensorflow as tf


def process_image(image):
    img = tf.keras.preprocessing.image.img_to_array(image)
    img = tf.image.resize_with_pad(img, 224, 224)
    img = tf.cast(img, tf.float32)
    return tf.expand_dims(img, 0)


def add_border(img, color=[0, 0, 255]):
    bordersize = 10
    border = cv2.copyMakeBorder(
        img,
        top=bordersize,
        bottom=bordersize,
        left=bordersize,
        right=bordersize,
        borderType=cv2.BORDER_CONSTANT,
        value=color,
    )
    return border


model = tf.keras.models.load_model("./mlm_dumps/mobilenet_mask_detector.h5")

# Choose the camera from which to capture frames
cam = cv2.VideoCapture(0)

print("cam has image : %s" % cam.read()[0])

if cam.read() == False:
    cam.open()

if not cam.isOpened():
    print("Cannot open camera")


# running_score = 0
running_proba = 0
q = 0.01

while True:
    ret, frame = cam.read()

    img = process_image(frame)
    proba = model.predict(img)[0][0]

    # We are going to smooth the predictions with an
    # exponential moving average over the frames
    # logit = np.log((1 - proba) / proba)
    # running_score = ((1 - q) * logit) + q * running_score
    # running_proba = 1 / (1 + np.exp(running_score))

    running_proba = ((1 - q) * proba) + q * running_proba

    print(running_proba)

    if running_proba > 0.9:
        image = add_border(frame, [0, 255, 0])
    else:
        image = add_border(frame, [0, 0, 255])

    cv2.imshow("webcam", image)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cam.release()
cv2.destroyAllWindows()
