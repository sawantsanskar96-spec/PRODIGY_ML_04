#  Hand Gesture Recognition System (Live Webcam Based)

This project implements a **real-time Hand Gesture Recognition system** using a Convolutional Neural Network (CNN) trained on image data and integrated with a Flask-based web application supporting live webcam capture.

The system detects and classifies different hand gestures to enable intuitive human-computer interaction.

---

##  Features

-  CNN-based gesture classification (TensorFlow / Keras)
- 📷 Live webcam access via browser
- 🔒 Lock & Predict gesture functionality
- 📊 Confidence score display
- 🎨 Modern glassmorphism UI with animations
- 🖥️ Flask backend with JavaScript frontend integration
- 📈 Model accuracy visualization

---

##  Dataset

Dataset used: **LeapGestRecog**
- 20,000+ images
- 10 different hand gesture classes
- Multiple subjects
- Grayscale hand images

Kaggle Link:
https://www.kaggle.com/datasets/gti-upm/leapgestrecog

---

##  Model Architecture

The CNN model consists of:

- Conv2D (32 filters)
- MaxPooling
- Conv2D (64 filters)
- MaxPooling
- Fully Connected Layer (128 units)
- Output Layer (10 gesture classes, Softmax)

## Loss Function:
Categorical Crossentropy

## Optimizer:
Adam


##  Model Performance

- Dataset Size: 20,000 images
- Classes: 10
- Test Accuracy: ~97%–99% (varies slightly per run)

The model achieves high classification accuracy due to clean dataset and CNN feature extraction capability.

---

##  Web Application Workflow

1. Browser requests camera access
2. Live video stream displayed
3. User performs gesture
4. Clicks "Lock & Predict"
5. Frame sent to Flask backend
6. CNN predicts gesture
7. Prediction + confidence displayed

---

##  Technologies Used

- Python
- TensorFlow / Keras
- OpenCV
- Flask
- HTML
- CSS
- JavaScript
- NumPy
- Matplotlib

