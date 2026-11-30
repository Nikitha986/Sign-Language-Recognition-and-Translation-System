import cv2
import mediapipe as mp
import numpy as np
import pickle
import google.generativeai as genai
from PIL import Image, ImageTk
import tkinter as tk
import nltk
from nltk.corpus import stopwords
from nltk import pos_tag
from nltk.tokenize import word_tokenize
from gtts import gTTS
import os
from mutagen.mp3 import MP3
from googletrans import Translator
import pygame
import time
from warnings import filterwarnings
filterwarnings('ignore')

# Import with error handling for importlib.metadata
try:
    import importlib.metadata
    # This might trigger the error, so we'll handle it
except AttributeError:
    print("Warning: importlib.metadata issue detected, but continuing...")

translator = Translator()

# Download NLTK resources
try:
    nltk.download('punkt', quiet=True)
    nltk.download('stopwords', quiet=True)
    nltk.download('averaged_perceptron_tagger', quiet=True)
except:
    print("NLTK downloads completed or failed silently")

# Initialize pygame mixer with error handling
try:
    pygame.mixer.init()
except pygame.error as e:
    print(f"Pygame mixer init warning: {e}")

# Global variables
capturing = False
captured_signs = []
complete_sentence = ""  # Initialize complete_sentence variable
recognized_letter = ""
recognized_word = ""

# Load two-hand ASL model with error handling
try:
    with open('two_hand.pkl', 'rb') as f:
        svm = pickle.load(f)
except FileNotFoundError:
    print("Error: two_hand.pkl file not found!")
    # Create a dummy SVM model for testing
    from sklearn.svm import SVC
    svm = SVC()
    print("Using dummy model - please ensure two_hand.pkl exists")

# Configure and initialize the Generative AI model with error handling
try:
    genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
    model = genai.GenerativeModel('gemini-2.0-flash')
    chat = model.start_chat(history=[])
except Exception as e:
    print(f"Gemini AI initialization error: {e}")
    # Create a dummy chat for testing
    class DummyChat:
        def send_message(self, text):
            class Response:
                text = f"Dummy response for: {text}"
            return Response()
    chat = DummyChat()

# Function to capture and append sign
def capture_sign():
    global capturing
    capturing = True

# Function to stop capturing and display the complete sentence
def stop_capture(nn, lan):
    global capturing, captured_signs, complete_sentence
    capturing = False
    if captured_signs:
        complete_word = ''.join(captured_signs)
        print("Recognized Words:", complete_word)

        # Remove stopwords and generate POS tags with error handling
        try:
            tokens = word_tokenize(complete_word.lower())
            stop_words = set(stopwords.words('english'))
            filtered_tokens = [word for word in tokens if word.isalnum() and word not in stop_words]
            pos_tags = pos_tag(filtered_tokens)
        except:
            filtered_tokens = complete_word.split()
            print("Using fallback tokenization")

        # Send recognized words to the Generative AI API with error handling
        try:
            response = chat.send_message("'" + str(complete_word + " ', {CONSTRUCT A GRAMATICALLY CORRECT SENTENCE USING THE PROVIDED WORDS, WITHOUT ADDING ADDITIONAL NOUNS OR ADJECTIVES"))
            complete_sentence = response.text
        except Exception as e:
            complete_sentence = f"Generated sentence: {complete_word}"
            print(f"Gemini API error, using fallback: {e}")
        
        print("Complete Sentence:", complete_sentence)
        ans = str(complete_sentence)
        print(ans)
        
        # Save original English audio with error handling
        try:
            myobj = gTTS(text=ans, lang='en', slow=False)
            myobj.save("voice.mp3")
            
            # Play audio with error handling
            try:
                song = MP3("voice.mp3")
                pygame.mixer.init()
                pygame.mixer.music.load('voice.mp3')
                pygame.mixer.music.play()
                # Use non-blocking sleep
                root.after(int(song.info.length * 1000), lambda: None)
            except Exception as e:
                print(f"Audio playback error: {e}")
        except Exception as e:
            print(f"TTS error: {e}")

        if nn == 1 or nn == 2 or nn == 3:
            try:
                translated_text = translator.translate(ans, dest=lan).text
                print("Translated text: {}".format(translated_text))
                trans_label.config(text=translated_text)  # Updating the sentence label
                
                # Convert the translated text to speech with error handling
                try:
                    speech = gTTS(translated_text, lang=lan, slow=False)
                    speech_file = "output.mp3"
                    speech.save(speech_file)
                    song = MP3("output.mp3")
                    pygame.mixer.init()
                    pygame.mixer.music.load('output.mp3')
                    pygame.mixer.music.play()
                    root.after(int(song.info.length * 1000), lambda: None)
                except Exception as e:
                    print(f"Translation TTS error: {e}")
            except Exception as e:
                print(f"Translation error: {e}")

        # Additional translations with error handling
        try:
            translated_text1 = translator.translate(ans, dest='ta').text
            print("Tamil translation: {}".format(translated_text1))
        except:
            print("Tamil translation failed")

        try:
            translated_text2 = translator.translate(ans, dest='hi').text
            print("Hindi translation: {}".format(translated_text2))
        except:
            print("Hindi translation failed")

        # Save to file with error handling
        try:
            f = open('data.txt', 'a')
            f.write(complete_sentence + '\n')
            f.close()
        except Exception as e:
            print(f"File save error: {e}")

        # Reset captured signs for the next sentence
        captured_signs = []

# Rest of your Tkinter GUI setup remains the same...
# [Keep all your Tkinter code as is]

# Tkinter GUI setup
root = tk.Tk()
root.geometry("1550x800")
root.config(bg="cyan")
root.resizable(0, 0)
root.title("Two-Hand ASL Recognition with Gemini")

# Canvas for displaying video feed
canvas = tk.Canvas(root, width=1000, height=600)
canvas.pack()

# Labels for displaying information
class_label = tk.Label(root, text="", font=("Helvetica", 16), bg="cyan")
class_label.pack(side=tk.BOTTOM)

sentence_label = tk.Label(root, text="", font=("Helvetica", 16), bg="cyan")
sentence_label.pack(side=tk.TOP)

letter_label = tk.Label(root, text="", font=("Helvetica", 16), bg="cyan")
letter_label.pack(side=tk.TOP)

trans_label = tk.Label(root, text="", font=("Helvetica", 16), bg="cyan")
trans_label.place(x=20, y=670)

word_label = tk.Label(root, text="", font=("Helvetica", 16), bg="cyan")
word_label.pack(side=tk.TOP)

# Buttons
stop_button_tamil = tk.Button(root, text="Translate Tamil", command=lambda: stop_capture(1, 'ta'), 
                             font=("Helvetica", 16), width=20)
stop_button_tamil.place(x=700, y=250)

stop_button_kannada = tk.Button(root, text="Translate Kannada", command=lambda: stop_capture(2, 'kn'), 
                               font=("Helvetica", 16), width=20)
stop_button_kannada.place(x=700, y=310)

stop_button_hindi = tk.Button(root, text="Translate Hindi", command=lambda: stop_capture(3, 'hi'), 
                             font=("Helvetica", 16), width=20)
stop_button_hindi.place(x=700, y=370)

stop_button_english = tk.Button(root, text="Create English Sentence", command=lambda: stop_capture(4, ''), 
                               font=("Helvetica", 16), width=20)
stop_button_english.place(x=700, y=430)

capture_button = tk.Button(root, text="Capture Sign", command=capture_sign, width=20, height=3)
capture_button.pack(side=tk.LEFT, padx=10, pady=10)

# Function to add space after the word
def add_space():
    global captured_signs
    if captured_signs and captured_signs[-1] != ' ':
        captured_signs.append(' ')
        print("Space added.")
        word_label.config(text=f"Space Added: {''.join(captured_signs)} (Space Added)")

# Function to remove the last captured sign
def remove_last_sign():
    global captured_signs
    if captured_signs:
        captured_signs.pop()  # Remove the last element from the list
        print("Last sign removed.")
        word_label.config(text=f"Recognized Word: {''.join(captured_signs)}")

backspace_button = tk.Button(root, text="Backspace", command=remove_last_sign, width=20, height=3)
backspace_button.pack(side=tk.LEFT, padx=10, pady=10)

# MediaPipe setup for two-hand recognition
mp_drawing = mp.solutions.drawing_utils
mp_drawing_styles = mp.solutions.drawing_styles
mp_hands = mp.solutions.hands


# Main camera loop with error handling
try:
    with mp_hands.Hands(
        model_complexity=0,
        min_detection_confidence=0.5,
        min_tracking_confidence=0.5) as hands:
        
        cap = cv2.VideoCapture(0)
        
        while cap.isOpened():
            success, image = cap.read()

            if not success:
                print("Ignoring empty camera frame.")
                continue

            image = cv2.resize(image, (500, 500))
            image.flags.writeable = False
            image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            results = hands.process(image)

            image.flags.writeable = True
            image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

            Class = ""  # Initialize Class variable

            if results.multi_hand_landmarks:
                n = len(results.multi_hand_landmarks)
                if n == 2:  # Only process when both hands are detected
                    for hand_landmarks in results.multi_hand_landmarks:
                        mp_drawing.draw_landmarks(
                            image,
                            hand_landmarks,
                            mp_hands.HAND_CONNECTIONS,
                            mp_drawing_styles.get_default_hand_landmarks_style(),
                            mp_drawing_styles.get_default_hand_connections_style())
                    
                    without_garbage = []
                    clean = []
                    for i in range(n):
                        data = results.multi_hand_landmarks[i]
                        data = str(data)
                        data = data.strip().split('\n')

                        garbage = ['landmark {', '  visibility: 0.0', '  presence: 0.0', '}']

                        for item in data:
                            if item not in garbage:
                                without_garbage.append(item)

                        for item in without_garbage:
                            item = item.strip()
                            clean.append(item[2:])

                        for i in range(0, len(clean)):
                            clean[i] = float(clean[i])
                    
                    # Predict using the two-hand model with error handling
                    try:
                        Class = svm.predict(np.array(clean).reshape(-1, 189))
                        Class = Class[0]
                        print(f"Recognized: {Class}")
                    except Exception as e:
                        Class = "?"
                        print(f"Prediction error: {e}")
                    
                    # Display the recognized character
                    cv2.putText(image, str(Class), (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 
                                2, (255, 0, 0), 2)
                    
                    if capturing:
                        # Append recognized sign to the list
                        captured_signs.append(str(Class))
                        
                        # Display the recognized class on the label
                        class_label.config(text=f"Recognized Class: {Class}")
                        
                        # Reset capturing to False after appending the sign
                        capturing = False

                    # Update the letter label with the recognized letter
                    letter_label.config(text=f"Recognized Letter: {Class}")
                    recognized_letter = Class

                    if recognized_letter == 'Q':  # Use Q for space (as in your original code)
                        add_space()

                    # Update the word label with the recognized word
                    word_label.config(text=f"Recognized Word: {''.join(captured_signs)}")
                    recognized_word = ''.join(captured_signs)
                else:
                    # Show message when two hands are not detected
                    cv2.putText(image, "Show Both Hands", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 
                                1, (0, 0, 255), 2)
            else:
                # Show message when no hands are detected
                cv2.putText(image, "No Hands Detected", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 
                            1, (0, 0, 255), 2)

            # Create final frame with demo image side by side
            # final_frame = cv2.hconcat([image, demo])
            
            # Convert to PIL Image and display on canvas
            img = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(img)
            img = ImageTk.PhotoImage(img)
            canvas.create_image(0, 0, anchor=tk.NW, image=img)
            canvas.image = img  # Keep a reference to prevent garbage collection
            
            # Update the sentence label with the complete sentence
            sentence_label.config(text=f"Complete Sentence: {complete_sentence}")
            
            root.update()

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        cap.release()
        
except Exception as e:
    print(f"Main loop error: {e}")

cv2.destroyAllWindows()
root.mainloop()
