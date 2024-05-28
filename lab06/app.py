import keras
import numpy as np
import streamlit as st
import tensorflow as tf
from PIL import Image

st.title("Cats vs Dogs Classification Example")


def process_image(image, IMG_WIDTH=224, IMG_HEIGHT=224):
    img = tf.convert_to_tensor(np.array(image))
    img = tf.image.resize_with_pad(img, IMG_WIDTH, IMG_HEIGHT)
    img = tf.cast(img, tf.int16)
    return tf.expand_dims(img, 0)


def predict(model, img):
    pred = model.predict(img)
    return pred[0][1]


model = keras.models.load_model("../models/mobilenet_cats_vs_dogs.keras")

uploaded_file = st.file_uploader("Choose an image...", type="jpg")
if uploaded_file is not None:
    image = Image.open(uploaded_file)
    img = process_image(image)
    st.image(image, caption="Uploaded Image.", use_column_width=True)
    st.write("")
    st.write("Classifying ...")
    label = predict(model, img)
    st.write(f"Dog: {label*100:.2f}%")
    st.write(f"Cat: {100*(1-label):.2f}%")
