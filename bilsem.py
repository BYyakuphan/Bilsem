import cv2
import numpy as np
import mediapipe as mp
import joblib
import os

from sklearn.svm import SVC
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

#,'E','F','G','Ğ','H','I','İ','J','K','L','M','N','O','Ö','P','R','S','Ş','T','U','Ü','V','Y','Z'] # Tanımak istediğiniz işaretler
DATA_PATH = os.path.join('data') 
ACTIONS = ['A', 'B', 'C', 'D']
NO_SEQUENCES = 100 
MODEL_FILENAME = 'svm_sign_language_model.pkl' 



mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.5)
mp_drawing = mp.solutions.drawing_utils


def extract_features(results):
   
    if results.multi_hand_landmarks:
   
        landmarks = results.multi_hand_landmarks[0].landmark
        
   
        wrist_x = landmarks[0].x
        wrist_y = landmarks[0].y
        wrist_z = landmarks[0].z
        
        feature_vector = []
        for landmark in landmarks:
           
            relative_x = landmark.x - wrist_x
            relative_y = landmark.y - wrist_y
            relative_z = landmark.z - wrist_z
            
            feature_vector.extend([relative_x, relative_y, relative_z])
            
      
        return np.array(feature_vector)
    
    return None 




def collect_data():
 
   
    print("Folders setting....")
    for action in ACTIONS:
        os.makedirs(os.path.join(DATA_PATH, action), exist_ok=True)
    
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Cam cannot be opened.")
        return

    for action in ACTIONS:
        print(f'\n>>>  please ready for {action} ')
        cv2.waitKey(2000) 

        for sequence in range(NO_SEQUENCES):
            ret, frame = cap.read()
            if not ret: break

            image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = hands.process(image)
            image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
            
            
            features = extract_features(results)
            
           
            if features is not None:
                for hand_landmarks in results.multi_hand_landmarks:
                    mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS,
                                             mp_drawing.DrawingSpec(color=(0, 255, 0), thickness=2, circle_radius=2), 
                                             mp_drawing.DrawingSpec(color=(255, 0, 0), thickness=2, circle_radius=2))
                
                
                npy_path = os.path.join(DATA_PATH, action, str(sequence))
                np.save(npy_path, features)
                
                cv2.putText(frame, f'Saving..: {action} - Ex: {sequence+1}/{NO_SEQUENCES}', (10, 30), 
                           cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2, cv2.LINE_AA)
            else:
                 cv2.putText(frame, 'Please make hand visible', (10, 30), 
                           cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2, cv2.LINE_AA)

            cv2.imshow('Data collection mode', frame)

            if cv2.waitKey(10) & 0xFF == ord('q'):
                cap.release()
                cv2.destroyAllWindows()
                return

    cap.release()
    cv2.destroyAllWindows()




def train_and_save_svm_model():
    
  
    X = [] 
    y = [] 
    
    print("\nData uploading...")
    for action in ACTIONS:
        for sequence in range(NO_SEQUENCES):
            npy_path = os.path.join(DATA_PATH, action, f'{sequence}.npy')
            
            if os.path.exists(npy_path):
                features = np.load(npy_path)
                X.append(features)
                y.append(action)

    if len(X) == 0:
        print("An error occured.")
        return
        
    X = np.array(X)
    y = np.array(y)
    
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print(f"Total data size: {X.shape}")
    print(f"EDucation data size: {X_train.shape}")
    
   
    svm_model = SVC(kernel='linear') 
    print("\nSVM model educating...")
    svm_model.fit(X_train, y_train)
    print("Education completed")
    
   
    y_pred = svm_model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    print(f"Model Test Accuracy: {accuracy*100:.2f}%")
    
   
    joblib.dump(svm_model, MODEL_FILENAME)
    print(f"\nThe model was successfully saved: {MODEL_FILENAME}")




def real_time_recognition():
   
    
    if not os.path.exists(MODEL_FILENAME):
        print("ERROR")
        return

    try:
       
        model = joblib.load(MODEL_FILENAME)
        print(f"\nThe model was successfully saved: {MODEL_FILENAME}")
    except Exception as e:
        print(f"ERROR: {e}")
        return
    
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Cam cannot be opened.")
        return
    
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret: break

        image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        image.flags.writeable = False
        results = hands.process(image)
        image.flags.writeable = True
        image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

       
        features = extract_features(results)
        
        predicted_sign = "..."
        
        if features is not None:
            
            prediction = model.predict(features.reshape(1, -1))[0]
            predicted_sign = prediction
            
          
            if results.multi_hand_landmarks:
                for hand_landmarks in results.multi_hand_landmarks:
                    mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS,
                                             mp_drawing.DrawingSpec(color=(0, 255, 0), thickness=2, circle_radius=2),
                                             mp_drawing.DrawingSpec(color=(255, 0, 0), thickness=2, circle_radius=2))

        
        cv2.putText(frame, f'Prediction: {predicted_sign}', (50, 50), 
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2, cv2.LINE_AA)
        
        cv2.imshow('Bilsem project', frame)

        if cv2.waitKey(10) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()






        